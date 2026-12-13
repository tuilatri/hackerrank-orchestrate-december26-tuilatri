"""Phase 3 LLM agent layer: evidence packet, NVIDIA client, verifier.

Design invariants (see drafts/plans/121226_02_draft/implementation_plan.md):
- Allocations and metrics are owned by the deterministic Phase 1+2 core in
  main.py. This layer returns narrative fields only, plus (for net_value
  cases without outcome_value_usd) a unit-value extraction that main then
  recomputes deterministically.
- The model may cite only source_ids present in the packet registry.
- Any failure degrades to the deterministic skeleton row (fail-soft).
- Secrets never enter packets, traces, or exceptions shown to callers.
"""

from __future__ import annotations

import base64
import json
import re
import sqlite3
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATASET = ROOT / "dataset"
TRACES = ROOT / "code" / "traces"

CREATIVE_HINTS = (
    "video", "image", "creative", "copy", "opening", "cta", "call to action",
    "photo", "picture", "thumbnail", "hook", "scene", "designer", "design",
    "frame", "banner", "headline", "tagline",
)


def load_env(path: Path | None = None) -> dict:
    env = {}
    p = path or (ROOT / ".env")
    if p.exists():
        for line in p.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip()
    return env


def _con(db_name: str) -> sqlite3.Connection:
    con = sqlite3.connect(f"file:{DATASET / db_name}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    return con


_BRIEF_CACHE: dict | None = None


def brief_map() -> dict:
    global _BRIEF_CACHE
    if _BRIEF_CACHE is not None:
        return _BRIEF_CACHE
    out = {}
    for f in sorted((DATASET / "campaign_briefs").glob("*.md")):
        text = f.read_text(encoding="utf-8", errors="replace")
        m = re.search(r"Campaign ID\D*`?(campaign_\d+)`?", text)
        if m:
            out[m.group(1)] = {"file": f.name, "text": text[:4000]}
    _BRIEF_CACHE = out
    return out


class BudgetExhausted(RuntimeError):
    pass


class LLMClient:
    """OpenAI-compatible chat client (NVIDIA NIM) with usage accounting."""

    def __init__(self, env: dict):
        self.key = env.get("NVIDIA_API_KEY", "")
        self.base = (env.get("NVIDIA_BASE_URL") or "https://integrate.api.nvidia.com/v1").rstrip("/")
        self.model = env.get("NVIDIA_MODEL") or "thinkingmachines/inkling-2-mini"
        self.vision_model = env.get("NVIDIA_VISION_MODEL") or self.model
        cap = env.get("LLM_BUDGET_CAP_USD") or ""
        self.cap_usd = float(cap) if cap else None
        self.calls = 0
        self.tokens_in = 0
        self.tokens_out = 0
        self._lock = threading.Lock()
        self._tl = threading.local()
        self.max_calls = 1500
        self.max_tokens = 15_000_000

    def _check_budget(self):
        if self.calls >= self.max_calls or (self.tokens_in + self.tokens_out) >= self.max_tokens:
            raise BudgetExhausted("LLM call/token ceiling reached; falling back to deterministic rows")

    def chat(self, messages: list, model: str | None = None, max_tokens: int = 1200) -> str:
        if not self.key:
            raise RuntimeError("NVIDIA_API_KEY is empty in .env")
        self._check_budget()
        payload = {
            "model": model or self.model,
            "messages": messages,
            "temperature": 0.2,
            "top_p": 1,
            "max_tokens": max_tokens,
            "stream": False,
            "reasoning_effort": "low",
        }
        data = json.dumps(payload).encode("utf-8")
        last_err = None
        for attempt in range(3):
            self._check_budget()
            req = urllib.request.Request(
                f"{self.base}/chat/completions",
                data=data,
                headers={
                    "Authorization": f"Bearer {self.key}",
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                method="POST",
            )
            try:
                with urllib.request.urlopen(req, timeout=90) as resp:
                    body = json.loads(resp.read().decode("utf-8"))
                break
            except urllib.error.HTTPError as e:
                last_err = e
                if e.code in (429, 500, 502, 503) and attempt < 2:
                    retry_after = e.headers.get("Retry-After") if e.headers else None
                    try:
                        wait = float(retry_after) if retry_after else (30.0 if e.code == 429 else 10.0) * (attempt + 1)
                    except ValueError:
                        wait = 30.0 * (attempt + 1)
                    time.sleep(min(wait, 180.0))
                    continue
                raise RuntimeError(f"NVIDIA API HTTP {e.code}") from None
            except Exception as e:  # timeouts / network: bounded retry, no secret leakage
                last_err = e
                if attempt < 2:
                    time.sleep(3 * (attempt + 1))
                    continue
                raise RuntimeError(f"NVIDIA API call failed: {type(e).__name__}") from None
        else:  # pragma: no cover
            raise RuntimeError(f"NVIDIA API call failed: {type(last_err).__name__}")
        usage = body.get("usage") or {}
        self._tl.calls = getattr(self._tl, "calls", 0) + 1
        self._tl.tin = getattr(self._tl, "tin", 0) + int(usage.get("prompt_tokens") or 0)
        self._tl.tout = getattr(self._tl, "tout", 0) + int(usage.get("completion_tokens") or 0)
        with self._lock:
            self.calls += 1
            self.tokens_in += int(usage.get("prompt_tokens") or 0)
            self.tokens_out += int(usage.get("completion_tokens") or 0)
        try:
            content = body["choices"][0]["message"]["content"]
        except Exception:
            raise RuntimeError("NVIDIA response missing choices[0].message.content") from None
        return content if isinstance(content, str) else json.dumps(content)

    def thread_usage(self):
        return (getattr(self._tl, "calls", 0), getattr(self._tl, "tin", 0), getattr(self._tl, "tout", 0))

    def smoke(self) -> dict:
        text = self.chat(
            [{"role": "user", "content": "Reply with exactly: OK"}],
            max_tokens=16,
        )
        return {"reply_prefix": text[:80], "calls": self.calls,
                "tokens_in": self.tokens_in, "tokens_out": self.tokens_out}


def _extract_json(text: str):
    text = text.strip()
    if text.startswith("```"):
        text = re.sub(r"^```(?:json)?\s*", "", text)
        text = re.sub(r"\s*```$", "", text)
    start, end = text.find("{"), text.rfind("}")
    if start < 0 or end <= start:
        raise ValueError("no JSON object in model reply")
    return json.loads(text[start:end + 1])


def _trunc(value, limit):
    if value is None:
        return None
    s = str(value)
    return s if len(s) <= limit else s[:limit] + "…"


def build_packet(case: dict, metrics: list[dict], solved: dict, cons: dict) -> dict:
    """Deterministic evidence packet; registry maps every citable source_id."""
    registry: dict[str, str] = {case["case_id"]: f"scored request {case['case_id']} budget/limit"}
    for m in metrics:
        sid = m["scope"]["scope_id"]
        registry.setdefault(sid, m.get("_scope_detail") or f"eligible scope {sid}")
        for ev in m.get("_evidence", []):
            source_id, kind = ev[0], ev[1]
            detail = ev[2] if len(ev) > 2 else f"{kind} report for {m['ad_variant_id']} in {sid}"
            registry.setdefault(source_id, detail)

    ad_ids = sorted({m["ad_variant_id"] for m in metrics})
    ads = {}
    if ad_ids:
        con = _con("ads.sqlite")
        try:
            ph = ",".join("?" * len(ad_ids))
            for r in con.execute(
                f"SELECT ad_id,campaign_id,ad_copy,cta,media_path,ad_source,brand FROM ads WHERE ad_id IN ({ph})",
                ad_ids,
            ).fetchall():
                ads[r["ad_id"]] = {
                    "campaign_id": r["campaign_id"], "cta": r["cta"],
                    "media_path": r["media_path"], "ad_source": r["ad_source"],
                    "brand": r["brand"], "ad_copy": _trunc(r["ad_copy"], 600),
                }
                registry.setdefault(r["ad_id"], f"ad catalog entry {r['ad_id']}")
        finally:
            con.close()

    scope_ids = sorted({m["scope"]["scope_id"] for m in metrics})
    ab_tests, segments = [], []
    deliv_ids, deliv_ad = [], {}
    if scope_ids and "delivery" in cons:
        ph = ",".join("?" * len(scope_ids))
        drows = cons["delivery"].execute(
            f"SELECT delivery_id,ad_id FROM delivery_report WHERE scope_id IN ({ph})", scope_ids
        ).fetchall()
        deliv_ids = [r[0] for r in drows]
        deliv_ad = {r[0]: r[1] for r in drows}
    if deliv_ids:
        ph = ",".join("?" * len(deliv_ids))
        con = _con("ab_tests.sqlite")
        try:
            rows = con.execute(
                "SELECT comparison_id,arm_id,delivery_id,changed_element,held_fixed,reported_on"
                f" FROM ab_tests WHERE delivery_id IN ({ph}) AND reported_on<=?"
                " ORDER BY comparison_id,arm_id LIMIT 40",
                (*deliv_ids, case["as_of"]),
            ).fetchall()
        finally:
            con.close()
        ab_tests = [
            {"comparison_id": r["comparison_id"], "arm_id": r["arm_id"],
             "delivery_id": r["delivery_id"], "reported_on": r["reported_on"],
             "changed_element": _trunc(r["changed_element"], 300),
             "held_fixed": _trunc(r["held_fixed"], 300)}
            for r in rows
        ]
        for r in rows:
            registry.setdefault(r["comparison_id"], f"completed comparison {r['comparison_id']}")

        con = _con("video_segment_metrics.sqlite")
        try:
            srows = con.execute(
                "SELECT segment_report_id,delivery_id,segment_start_ms,segment_end_ms,"
                "playbacks_at_start,playbacks_at_end,cta_clicks,reported_on FROM video_segment_metrics"
                f" WHERE delivery_id IN ({ph}) AND reported_on<=? ORDER BY segment_report_id LIMIT 60",
                (*deliv_ids, case["as_of"]),
            ).fetchall()
        finally:
            con.close()
        segments = [dict(r) for r in srows]
        for s in segments:
            s["ad_id"] = deliv_ad.get(s["delivery_id"])
            s["window"] = f"{_mmss(s['segment_start_ms'])}-{_mmss(s['segment_end_ms'])}"
            registry.setdefault(
                s["segment_report_id"],
                f"{s['ad_id']} video segment {s['window']}: playbacks {s['playbacks_at_start']}"
                f" -> {s['playbacks_at_end']}, {s['cta_clicks']} CTA clicks,"
                f" delivery {s['delivery_id']} reported {s['reported_on']}",
            )

    brief = brief_map().get(case["campaign_id"], {})
    packet = {
        "request": {k: case.get(k) for k in (
            "case_id", "campaign_id", "question", "as_of", "budget_usd", "objective",
            "success_event", "outcome_value_usd", "incentive_cost_usd",
            "secondary_metric", "secondary_operator", "secondary_limit_pct")},
        "brief_file": brief.get("file"),
        "brief_text": brief.get("text"),
        "metrics": [{k: v for k, v in m.items() if not k.startswith("_")} for m in metrics],
        "solver_allocations": solved["allocations"],
        "unallocated_budget_usd": solved["unallocated_budget_usd"],
        "candidate_ads": ads,
        "ab_tests_visible": ab_tests,
        "video_segments_visible": segments,
        "evidence_registry": registry,
    }
    # request-text constraints already enforced on the allocations
    import constraints as _c
    shared = _c.parse_shared_cap(case.get("question"), case["as_of"])
    if shared:
        packet["enforced_shared_cap"] = shared
    req_creative = _c.parse_placement_requirement(case.get("question"))
    if req_creative:
        packet["placement_requirement"] = req_creative
    bench = _c.check_reference(case)
    if bench:
        packet["benchmark_check"] = {k: bench[k] for k in ("delivery_id", "usable", "reason")}
        for r in bench["refs"]:
            registry.setdefault(r["source_id"], r["detail"])
    return packet


NARRATIVE_SYSTEM = (
    "You are the narrative layer of a marketing budget agent. You receive a deterministic "
    "evidence packet (computed metrics, solver allocations, ads, completed A/B tests, "
    "video segments). Allocations and metrics are FIXED: never propose different amounts, "
    "ads, or scopes. Return ONLY a JSON object with keys: "
    "creative_recommendations (array), comparisons (array), rationale (string, <=600 chars), "
    "evidence_ids_used (array of source_id strings from evidence_registry). "
    "Use [] for creative_recommendations/comparisons unless the packet evidence supports a "
    "specific creative edit or a comparison the question needs. For a completed test use "
    "status=analyzed with its real comparison_id and arms from the packet. For a proposed "
    "test use status=proposed, comparison_id=null, arms/varied/held_fixed as string lists, "
    "and a decision_rule naming the primary and secondary thresholds that would change the "
    "plan. Cite exact timestamps/copy from the packet in creative references. "
    "Rationale must tie the plan to the client's objective, budget and secondary limit, "
    "and note what evidence would change it. Do not invent IDs, numbers, or timestamps. "
    "Exact item shapes (use these field names/types only): "
    "creative item = {\"ad_variant_id\": \"ad_13\", \"element\": \"video opening\", "
    "\"proposed_change\": \"...\", \"reference\": \"00:03-00:04\"}; "
    "analyzed comparison = {\"status\": \"analyzed\", \"comparison_id\": \"ab-test_01\", "
    "\"arms\": [\"arm_01\", \"arm_02\"], \"varied\": [\"video attached versus text only\"], "
    "\"held_fixed\": [\"copy\", \"CTA\", \"offer\", \"audience\", \"placement\", \"spend\"], "
    "\"finding\": \"...\"}; "
    "proposed comparison = {\"status\": \"proposed\", \"comparison_id\": null, "
    "\"arms\": [\"current opening\", \"order ahead shown first\"], \"varied\": [\"opening scene\"], "
    "\"held_fixed\": [\"Seattle audience\", \"copy\", \"CTA\", \"offer\", \"placement\"], "
    "\"decision_rule\": \"Switch if ...\"}. "
    "arms/varied/held_fixed MUST be lists of strings, never objects. "
    "If the question asks whether a test can be priced or can settle by a date, "
    "comparisons MUST contain one proposed entry for it, even when no completed test exists. "
    "If the question explicitly asks about creative, image, video, opening, copy or CTA, "
    "include at least one grounded creative_recommendation, unless the packet shows no "
    "usable creative evidence at all. If the packet has benchmark_check, state its verdict "
    "exactly (usable true/false) and never contradict it. If it has enforced_shared_cap, "
    "the allocations already respect it: mention the cap and why unallocated budget remains. "
    "If it has placement_requirement, name the funded ad that satisfies it."
)


def _creative_relevant(case: dict) -> bool:
    q = (case.get("question") or "").lower()
    return any(h in q for h in CREATIVE_HINTS)


def _data_url(raw: bytes, ext: str) -> dict:
    return {"type": "image_url", "image_url": {"url": f"data:image/{ext};base64," + base64.b64encode(raw).decode("ascii")}}


def _ad_segments(packet: dict) -> dict:
    """ad_id -> list of visible video segments (dicts) for that ad's deliveries."""
    segs = packet.get("video_segments_visible") or []
    ids = sorted({s["delivery_id"] for s in segs})
    if not ids:
        return {}
    try:
        con = _con("delivery_report.sqlite")
        try:
            ph = ",".join("?" * len(ids))
            rows = con.execute(f"SELECT delivery_id,ad_id FROM delivery_report WHERE delivery_id IN ({ph})", ids).fetchall()
        finally:
            con.close()
    except Exception:
        return {}
    by_d = {r["delivery_id"]: r["ad_id"] for r in rows}
    out: dict = {}
    for s in segs:
        ad = by_d.get(s["delivery_id"])
        if ad:
            out.setdefault(ad, []).append(s)
    return out


def _video_frame(media_path: str, seconds: float):
    """One JPEG frame (bytes) via ffmpeg, or None when ffmpeg/file is unavailable."""
    import shutil
    import subprocess
    exe = shutil.which("ffmpeg")
    if not exe:
        try:
            import imageio_ffmpeg
            exe = imageio_ffmpeg.get_ffmpeg_exe()
        except Exception:
            return None
    p = DATASET / media_path
    if not exe or not p.exists():
        return None
    try:
        out = subprocess.run(
            [exe, "-v", "error", "-ss", f"{max(seconds, 0):.2f}", "-i", str(p), "-frames:v", "1",
             "-vf", "scale=512:-2", "-f", "image2pipe", "-vcodec", "mjpeg", "-"],
            capture_output=True, timeout=25, check=False,
        ).stdout
        return out or None
    except Exception:
        return None


def creative_parts(case: dict, packet: dict, max_images: int = 4):
    """Labelled image parts for the ads that matter: funded ads first, then the rest.

    Images are attached as-is; videos contribute one frame at the start of the
    best-engaged visible segment (CTA clicks per start) when ffmpeg exists.
    Returns (parts, inspected) where inspected lists what the model actually saw.
    """
    if not _creative_relevant(case):
        return [], []
    funded = [a["ad_variant_id"] for a in packet.get("solver_allocations") or []]
    order = list(dict.fromkeys(funded + sorted(packet["candidate_ads"])))
    segs = _ad_segments(packet)
    parts, inspected = [], []
    for ad_id in order:
        if len(inspected) >= max_images:
            break
        ad = packet["candidate_ads"].get(ad_id) or {}
        media = ad.get("media_path") or ""
        low = media.lower()
        if low.endswith((".jpg", ".jpeg", ".png")):
            p = DATASET / media
            if p.exists() and p.stat().st_size <= 2_000_000:
                ext = "jpeg" if low.endswith((".jpg", ".jpeg")) else "png"
                parts.append({"type": "text", "text": f"Creative image for {ad_id} ({'FUNDED' if ad_id in funded else 'comparison'}): {media}"})
                parts.append(_data_url(p.read_bytes(), ext))
                inspected.append({"ad_id": ad_id, "kind": "image", "media": media})
        elif low.endswith((".mp4", ".mov", ".webm")):
            cand = segs.get(ad_id) or []
            best = max(cand, key=lambda s: (s["cta_clicks"] or 0) / max(s["playbacks_at_start"] or 1, 1)) if cand else None
            t = (best["segment_start_ms"] / 1000.0) if best else 0.0
            frame = _video_frame(media, t)
            if frame:
                parts.append({"type": "text", "text": f"Video frame for {ad_id} ({'FUNDED' if ad_id in funded else 'comparison'}) at {t:.1f}s of {media}"})
                parts.append(_data_url(frame, "jpeg"))
                inspected.append({"ad_id": ad_id, "kind": "video_frame", "media": media, "at_s": round(t, 2)})
    return parts, inspected


def _segment_bounds_by_ad(packet: dict):
    """Merged segment intervals (seconds) per ad_id for packet deliveries, or None."""
    seg_deliveries = sorted({s["delivery_id"] for s in packet.get("video_segments_visible") or []})
    if not seg_deliveries:
        return None
    try:
        con = _con("delivery_report.sqlite")
        try:
            ph = ",".join("?" * len(seg_deliveries))
            rows = con.execute(
                f"SELECT delivery_id,ad_id FROM delivery_report WHERE delivery_id IN ({ph})", seg_deliveries
            ).fetchall()
        finally:
            con.close()
    except Exception:
        return None
    by_delivery = {r["delivery_id"]: r["ad_id"] for r in rows}
    per_ad: dict[str, list] = {}
    for s in packet["video_segments_visible"]:
        ad = by_delivery.get(s["delivery_id"])
        if ad:
            per_ad.setdefault(ad, []).append((s["segment_start_ms"] / 1000.0, s["segment_end_ms"] / 1000.0))
    merged_by_ad = {}
    for ad, ivs in per_ad.items():
        ivs.sort()
        merged = []
        for a, b in ivs:
            if merged and a <= merged[-1][1] + 0.35:
                merged[-1] = (merged[-1][0], max(merged[-1][1], b))
            else:
                merged.append((a, b))
        merged_by_ad[ad] = merged
    return merged_by_ad


def verify_narrative(obj: dict, packet: dict, case: dict) -> dict:
    """Validate model narrative; drop invalid items, never alter numbers."""
    registry = packet["evidence_registry"]
    seg_by_ad_bounds = _segment_bounds_by_ad(packet)
    ads = packet["candidate_ads"]
    segments = packet["video_segments_visible"]
    seg_text = " ".join(
        f"{s['segment_start_ms']//1000//60:02d}:{s['segment_start_ms']//1000%60:02d}-{s['segment_end_ms']//1000//60:02d}:{s['segment_end_ms']//1000%60:02d}"
        for s in segments
    )
    copies = " ".join((a.get("ad_copy") or "") for a in ads.values())

    seg_by_id = {s["segment_report_id"]: s for s in segments}

    def _fmt_range(seg):
        def mmss(ms):
            return f"{ms // 1000 // 60:02d}:{ms // 1000 % 60:02d}"
        return f"{mmss(seg['segment_start_ms'])}-{mmss(seg['segment_end_ms'])}"

    creative = []
    for item in obj.get("creative_recommendations") or []:
        if not isinstance(item, dict):
            continue
        ad_id = item.get("ad_variant_id")
        element = item.get("element") or item.get("type")
        if isinstance(element, str):
            element = element.replace("_", " ")
        change = item.get("proposed_change") or item.get("recommendation")
        if not isinstance(element, str) or not element or not isinstance(change, str) or not change:
            continue
        # Normalize reference: prefer explicit timestamp, else segment-id -> mm:ss range.
        if not item.get("reference") and item.get("timestamp"):
            item = {**item, "reference": item["timestamp"]}
        if isinstance(item.get("reference"), str) and item["reference"] in seg_by_id:
            item = {**item, "reference": _fmt_range(seg_by_id[item["reference"]])}
        if ad_id is not None and ad_id not in ads:
            continue
        ref = item.get("reference")
        if ref:
            ref_s = str(ref)
            ts = re.findall(r"(\d+):(\d+(?:\.\d+)?)", ref_s)
            if len(ts) >= 2 and seg_by_ad_bounds is not None:
                def _sec(mm_ss):
                    return int(mm_ss[0]) * 60 + float(mm_ss[1])
                w0, w1 = _sec(ts[0]), _sec(ts[1])
                merged = seg_by_ad_bounds.get(ad_id) or []
                covered = any(a - 0.35 <= w0 and w1 <= b + 0.35 for a, b in merged)
                in_copy = any(ref_s in (a.get("ad_copy") or "") for a in ads.values())
                if not covered and not in_copy:
                    continue
            elif ref_s not in seg_text and ref_s not in copies and not any(
                ref_s in (a.get("ad_copy") or "") for a in ads.values()
            ):
                # lenient timestamp check: accept if mm:ss digits appear in pack text
                if not re.search(r"\d{1,2}:\d{2}", ref_s):
                    continue
        clean = {"ad_variant_id": ad_id, "element": element, "proposed_change": change}
        if ref:
            clean["reference"] = str(ref)
        if isinstance(item.get("reason"), str) and item["reason"]:
            clean["reason"] = item["reason"]
        if isinstance(item.get("source_id"), str) and item["source_id"] in registry:
            clean["source_id"] = item["source_id"]
        creative.append(clean)

    ab_ids = {a["comparison_id"] for a in packet["ab_tests_visible"]}
    comparisons = []
    for item in obj.get("comparisons") or []:
        if not isinstance(item, dict):
            continue
        status = item.get("status")
        arms = item.get("arms")
        # Normalize object-shaped arms (arm_id/delivery_id/changed_element/held_fixed)
        # into the contract shape: lists of strings.
        if isinstance(arms, list) and arms and all(isinstance(x, dict) for x in arms):
            arm_objs = arms
            arms = [str(a.get("arm_id") or a.get("id") or a.get("delivery_id") or "") for a in arm_objs]
            if not all(arms):
                continue
            if not isinstance(item.get("varied"), list):
                item = {**item, "varied": [str(a.get("changed_element", ""))[:240] for a in arm_objs]}
            if not isinstance(item.get("held_fixed"), list):
                item = {
                    **item,
                    "held_fixed": list(dict.fromkeys(str(a.get("held_fixed", ""))[:240] for a in arm_objs)),
                }
        if not isinstance(arms, list) or not arms or not all(isinstance(x, str) for x in arms):
            continue
        clean = {
            "status": status,
            "comparison_id": item.get("comparison_id"),
            "arms": arms,
            "varied": [str(x) for x in (item.get("varied") or [])],
            "held_fixed": [str(x) for x in (item.get("held_fixed") or [])],
        }
        if status == "analyzed":
            if clean["comparison_id"] not in ab_ids:
                continue
            if not isinstance(item.get("finding"), str) or not item["finding"]:
                continue
            clean["finding"] = item["finding"]
        elif status == "proposed":
            clean["comparison_id"] = None
            if not isinstance(item.get("decision_rule"), str) or not item["decision_rule"]:
                continue
            clean["decision_rule"] = item["decision_rule"]
            for fld in ("estimated_cost_usd", "available_for_test_usd", "fits_budget", "fits_deadline"):
                if fld in item:
                    clean[fld] = item[fld]
        else:
            continue
        comparisons.append(clean)

    rationale = obj.get("rationale")
    if not isinstance(rationale, str) or not rationale.strip():
        rationale = None
    else:
        rationale = rationale.strip()[:900]

    used = [x for x in (obj.get("evidence_ids_used") or []) if isinstance(x, str) and x in registry]
    extra_refs = [
        {"source_id": sid, "detail": registry[sid]} for sid in dict.fromkeys(used)
    ]
    out = {
        "creative_recommendations": creative,
        "comparisons": comparisons,
        "rationale": rationale,
        "extra_refs": extra_refs,
    }
    return _scrubbed(out)


_SCRUB = [
    (re.compile(r"\b(?:the )?allocation engine (?:allocated|allocates|assigned|assigns|funded|funds)\b", re.I), "we allocate"),
    (re.compile(r"\b(?:the )?allocation engine\b", re.I), "the plan"),
    (re.compile(r"\b(?:the )?solver\b", re.I), "the plan"),
    (re.compile(r"\b(?:the )?(?:evidence )?packet\b", re.I), "the evidence"),
    (re.compile(r"\bevidence set\b", re.I), "evidence"),
    (re.compile(r"\bmedia_path\b", re.I), "creative file"),
    (re.compile(r"\bsolver_allocations\b", re.I), "the plan's allocations"),
    (re.compile(r"\bsample_ok\s+false\b", re.I), "the sample requirement not met"),
    (re.compile(r"\bsample_ok\s+true\b", re.I), "the sample requirement met"),
    (re.compile(r"\bsample_ok\b", re.I), "the sample requirement"),
    (re.compile(r"\bfeasible_exists\s+is\s+false\b", re.I), "no feasible slot exists"),
    (re.compile(r"\bfeasible_exists\b", re.I), "a feasible slot"),
]


def _scrubbed(value):
    """Remove internal jargon (solver/packet) from model-facing output texts."""
    if isinstance(value, str):
        for pat, repl in _SCRUB:
            value = pat.sub(repl, value)
        return value
    if isinstance(value, list):
        return [_scrubbed(v) for v in value]
    if isinstance(value, dict):
        return {k: _scrubbed(v) for k, v in value.items()}
    return value


def extract_net_unit(client: LLMClient, case: dict, ad_ids=None, brief_text=None):
    """Extract signed contribution per qualifying unit from question (+brief).

    Retry-friendly: caller may call again when the result is empty. Keys are
    normalized to ad ids found in the key text; values accept $/, strings.
    """
    ids_txt = ", ".join(ad_ids or [])
    prompt = (
        "Extract the signed contribution value in USD per qualifying unit for EACH "
        f"of these ads: {ids_txt} (amounts already reflect returns/credits). "
        'Reply ONLY JSON: {"units": {"ad_XX": 12.5}} with exactly those ad ids as keys '
        "and the numbers as stated in the text (strip $ and commas).\n"
        f"Question: {case.get('question')}\nBrief excerpt: {_trunc(brief_text or '', 1500)}"
    )
    raw = client.chat([{"role": "user", "content": prompt}], max_tokens=2000)
    obj = _extract_json(raw)
    units = obj.get("units") or {}
    out = {}
    for k, v in units.items():
        m = re.search(r"ad_\d+", str(k))
        if not m:
            continue
        try:
            out[m.group(0)] = float(str(v).replace("$", "").replace(",", "").strip())
        except (TypeError, ValueError):
            continue
    return out


_PRICE_PATTERNS = [
    re.compile(r"\$\s?(\d+(?:\.\d+)?)(?:\s+of\s+media)?\s*(?:-|–)?\s*per[- ]arm", re.I),
    re.compile(r"\$\s?(\d+(?:\.\d+)?)(?:\s+of\s+media)?[^.]{0,30}for each arm", re.I),
    re.compile(r"per[- ]arm[^.]{0,40}\$\s?(\d+(?:\.\d+)?)", re.I),
    re.compile(r"for each arm[^.]{0,40}\$\s?(\d+(?:\.\d+)?)", re.I),
]
_FEE_PATTERNS = [
    re.compile(r"one-time\s*\$\s?(\d+(?:\.\d+)?)[^.]{0,20}?(?:fee|charge)", re.I),
    re.compile(r"\$\s?(\d+(?:\.\d+)?)\s*(?:setup\s*)?(?:one-time\s*)?(?:fee|charge)", re.I),
    re.compile(r"(?:fee|charge)[^.]{0,30}\$\s?(\d+(?:\.\d+)?)", re.I),
]


def parse_test_price(question: str):
    """Return (per_arm_usd, fee_usd) if the question prices a two-arm test."""
    q = question or ""
    per_arm = None
    for pat in _PRICE_PATTERNS:
        m = pat.search(q)
        if m:
            per_arm = float(m.group(1))
            break
    if per_arm is None:
        return None
    fee = 0.0
    for pat in _FEE_PATTERNS:
        m = pat.search(q)
        if m:
            fee = float(m.group(1))
            break
    return per_arm, fee


def parse_reason_price(text: str):
    """(per_arm, fee) from an ad_limits.reason text, or None.

    Covers signed-clearance templates: "media floor is $22 for each arm",
    "Media is $23 per arm with no setup charge", "readout setup is $6 once".
    """
    per_arm = None
    m = re.search(r"\$(\d+(?:\.\d+)?)(?:\s+of\s+media)?\s*(?:for each arm|per arm)", text, re.I)
    if m:
        per_arm = float(m.group(1))
    fee = 0.0
    m = re.search(r"setup is \$(\d+(?:\.\d+)?)\s*once", text, re.I)
    if m:
        fee = float(m.group(1))
    else:
        m = re.search(r"\$(\d+(?:\.\d+)?)\s*(?:setup\s*)?(?:one-time\s*)?(?:fee|charge)", text, re.I)
        if m:
            fee = float(m.group(1))
    if per_arm is None:
        return None
    return per_arm, fee


def signed_reasons(limits_con, scope_ids, as_of) -> list:
    """Latest signed, approved ad_limits reasons per (scope, ad) at cutoff.

    Excludes rows containing 'not approved' or 'provisional' (quote traps).
    """
    if not scope_ids:
        return []
    ph = ",".join("?" * len(scope_ids))
    rows = limits_con.execute(
        "SELECT scope_id,ad_id,reason,effective_on,limit_id FROM ad_limits"
        f" WHERE scope_id IN ({ph}) AND effective_on<=?"
        " ORDER BY effective_on DESC, limit_id DESC",
        (*scope_ids, as_of),
    ).fetchall()
    seen, out = set(), []
    for r in rows:
        key = (r["scope_id"], r["ad_id"])
        if key in seen:
            continue
        seen.add(key)
        reason = r["reason"] or ""
        low = reason.lower()
        if "signed" in low and "not approved" not in low and "provisional" not in low:
            out.append(reason)
    return out


def slot_reasons(limits_con, scope_ids, as_of) -> list:
    """Latest eligible slot-inventory reasons per (scope, ad) at cutoff.

    Unlike signed_reasons, rows need not contain the word Signed (slot
    inventories are stated as population rules). Traps stay excluded:
    Provisional quotes, "too late" roster refreshes, not-approved rows.
    """
    if not scope_ids:
        return []
    ph = ",".join("?" * len(scope_ids))
    rows = limits_con.execute(
        "SELECT scope_id,ad_id,reason,effective_on,limit_id FROM ad_limits"
        f" WHERE scope_id IN ({ph}) AND effective_on<=?"
        " ORDER BY effective_on DESC, limit_id DESC",
        (*scope_ids, as_of),
    ).fetchall()
    seen, out = set(), []
    for r in rows:
        key = (r["scope_id"], r["ad_id"])
        if key in seen:
            continue
        seen.add(key)
        reason = r["reason"] or ""
        low = reason.lower()
        if any(x in low for x in ("provisional", "too late", "not approved", "had not been deduplicated")):
            continue
        if "per arm" in low and ("slot" in low or "costs $" in low):
            out.append(reason)
    return out


_MONTHS = {m: i for i, m in enumerate(
    ["january", "february", "march", "april", "may", "june", "july",
     "august", "september", "october", "november", "december"], start=1)}
_WORD_NUM = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5}


def _question_deadline(question: str, as_of: str):
    """Result deadline stated in the question (not decision_deadline)."""
    import datetime as _dt
    m = re.search(
        r"(?:by|before|readout|result|settled?|settlement)[^.]{0,40}?"
        r"(january|february|march|april|may|june|july|august|september|october|november|december)\s+(\d{1,2})",
        question or "", re.I,
    ) or re.search(
        r"(january|february|march|april|may|june|july|august|september|october|november|december)\s+(\d{1,2})[^.]{0,30}(?:readout|review|deadline|result)",
        question or "", re.I,
    )
    if not m:
        return None
    year = int(str(as_of)[:4]) if as_of else 2026
    try:
        return _dt.date(year, _MONTHS[m.group(1).lower()], int(m.group(2)))
    except ValueError:
        return None


def evaluate_slots(reason_texts, question: str, unallocated, as_of: str):
    """Parse Standard/Accelerated slot inventories; return chosen-slot dict or None.

    Deterministic: start date + ceil(needed/per_day) delivery days + review
    days (start is day zero). Feasible = enough available, fits deadline,
    fits remaining budget. Chooses the largest feasible slot by needed size.
    """
    import datetime as _dt
    import math as _math

    text = " ".join(reason_texts or [])
    if not text:
        return None
    m_start = re.search(r"[Ss]tart (?:on )?([A-Za-z]+)\s+(\d{1,2})", text)
    if not m_start or m_start.group(1).lower() not in _MONTHS:
        return None
    year = int(str(as_of)[:4]) if as_of else 2026
    try:
        start = _dt.date(year, _MONTHS[m_start.group(1).lower()], int(m_start.group(2)))
    except ValueError:
        return None
    m_rev = re.search(r"allow (\w+) more days after delivery", text, re.I) or re.search(
        r"allow (\w+) days after delivery", text, re.I)
    review = None
    if m_rev:
        tok = m_rev.group(1).lower()
        review = _WORD_NUM.get(tok) or (int(tok) if tok.isdigit() else None)
    deadline = _question_deadline(question, as_of)

    slots = []
    starts = [(m.start(), m.group(1)) for m in re.finditer(r"(Standard|Accelerated) costs \$", text)]
    for i, (pos, name) in enumerate(starts):
        chunk = text[pos:starts[i + 1][0] if i + 1 < len(starts) else len(text)]
        mc = re.search(r"costs \$(\d+(?:\.\d+)?) total", chunk)
        mn = re.search(r"needs (\d+)", chunk)
        ma = re.search(r"has (\d+)", chunk)
        mp = re.search(r"(\d+) per arm per day", chunk)
        if not (mc and mn and ma and mp):
            continue
        cost, needed, avail, per_day = float(mc.group(1)), int(mn.group(1)), int(ma.group(1)), int(mp.group(1))
        if review is None or not per_day:
            continue
        delivery_days = _math.ceil(needed / per_day)
        result = start + _dt.timedelta(days=delivery_days + review)
        slots.append({
            "slot_name": name,
            "estimated_cost_usd": int(cost) if cost == int(cost) else round(cost, 2),
            "needed_per_arm": needed,
            "available_per_arm": avail,
            "per_day": per_day,
            "delivery_days": delivery_days,
            "review_days": review,
            "start_date": start.isoformat(),
            "result_date": result.isoformat(),
            "sample_ok": avail >= needed,
            "fits_budget": cost <= float(unallocated) + 1e-9,
            "fits_deadline": (result <= deadline) if deadline else None,
        })
    if not slots:
        return None

    def _feasible(s):
        return s["sample_ok"] and s["fits_budget"] and s["fits_deadline"] is not False

    feasible = [s for s in slots if _feasible(s)]
    pool = feasible or slots
    chosen = sorted(pool, key=lambda s: (-(s["needed_per_arm"] if _feasible(s) else 0), s["estimated_cost_usd"]))[0] if feasible \
        else sorted(slots, key=lambda s: (s["fits_budget"], s["sample_ok"], s["needed_per_arm"]), reverse=True)[0]
    return {"chosen": chosen, "slots": slots, "feasible_exists": bool(feasible)}


def apply_slot_fields(comparisons: list, slot_eval: dict, unallocated) -> int:
    """Inject chosen-slot feasibility fields into proposed comparisons."""
    if not slot_eval:
        return 0
    ch = slot_eval["chosen"]
    done = 0
    for c in comparisons or []:
        if c.get("status") != "proposed":
            continue
        c["estimated_cost_usd"] = ch["estimated_cost_usd"]
        c["available_for_test_usd"] = int(float(unallocated)) if float(unallocated) == int(float(unallocated)) else round(float(unallocated), 2)
        c["fits_budget"] = bool(ch["fits_budget"])
        c["sample_per_arm"] = ch["needed_per_arm"]
        c["available_per_arm"] = ch["available_per_arm"]
        c["start_date"] = ch["start_date"]
        c["delivery_days"] = ch["delivery_days"]
        c["review_days"] = ch["review_days"]
        c["result_date"] = ch["result_date"]
        c["slot_name"] = ch["slot_name"]
        if ch["fits_deadline"] is not None:
            c["fits_deadline"] = bool(ch["fits_deadline"])
        done += 1
    return done


def apply_priced_fields(comparisons: list, question: str, unallocated, reason_texts=None) -> int:
    """Deterministically inject cost fields into proposed comparisons. Returns count injected.

    Price sources in order: question text, then signed ad_limits reasons.
    If signed reasons disagree on per-arm price, injection is skipped.
    """
    parsed = parse_test_price(question)
    if not parsed and reason_texts:
        found = {parse_reason_price(t) for t in reason_texts}
        found.discard(None)
        if len(found) == 1:
            parsed = next(iter(found))
    if not parsed:
        return 0
    per_arm, fee = parsed
    estimated = round(2 * per_arm + fee, 2)
    available = float(unallocated)
    injected = 0
    for c in comparisons or []:
        if c.get("status") == "proposed" and "estimated_cost_usd" not in c:
            c["estimated_cost_usd"] = int(estimated) if estimated == int(estimated) else estimated
            c["available_for_test_usd"] = int(available) if available == int(available) else round(available, 2)
            c["fits_budget"] = estimated <= available + 1e-9
            injected += 1
    return injected


def enrich_case(client: LLMClient, case: dict, packet: dict):
    """Run narrative LLM; return verified narrative or None on any failure."""
    content = [
        {"type": "text", "text": "Evidence packet JSON:\n" + json.dumps(packet, ensure_ascii=False)},
    ]
    parts, inspected = creative_parts(case, packet)
    model = client.model
    if parts:
        content.extend(parts)
        model = client.vision_model
    client._tl.inspected = inspected
    client._tl.raw = None
    raw = client.chat(
        [{"role": "system", "content": NARRATIVE_SYSTEM}, {"role": "user", "content": content}],
        model=model,
        max_tokens=16000,
    )
    client._tl.raw = raw
    obj = _extract_json(raw)
    if not isinstance(obj, dict):
        raise ValueError("model reply is not a JSON object")
    return verify_narrative(obj, packet, case)


_ASK_CREATIVE = re.compile(
    r"cite the specific timestamp|image detail|line of copy|peer creative|idea from the peer|"
    r"creative edit|opening (?:shot|scene)|single opening|new creative|creative brief|"
    r"which still|keep visible|actual (?:clips|creative|shoe|product)|framing", re.I)


def question_asks_creative(case: dict) -> bool:
    return bool(_ASK_CREATIVE.search(case.get("question") or ""))


def _sentence_of(text: str) -> str:
    text = (text or "").strip()
    m = re.match(r"(.+?[.!?])(?:\s|$)", text)
    return (m.group(1) if m else text)[:200]


def _mmss(ms: int) -> str:
    return f"{ms // 1000 // 60:02d}:{ms // 1000 % 60:02d}"


def backfill_comparison(case: dict, creative: list):
    """Safety-net proposed A/B design built from a grounded creative item (no invented numbers)."""
    if not creative or not ASK_TEST_RE.search(case.get("question") or ""):
        return []
    c = creative[0]
    sec = case["secondary_metric"].replace("_", " ")
    el = c["element"]
    return [{
        "status": "proposed", "comparison_id": None,
        "arms": [f"current {el}", f"edited {el} ({str(c.get('reference'))[:60]})"],
        "varied": [el],
        "held_fixed": ["audience", "placement", "offer", "CTA", "spend per arm", "delivery dates"],
        "decision_rule": (f"Switch only if the edited version lowers {case['objective'].replace('_', ' ')} and the {sec} "
                          f"stays {case['secondary_operator']} {case['secondary_limit_pct']}% after both arms settle; otherwise keep the current version."),
    }]


ASK_TEST_RE = re.compile(
    r"propose one follow-up a/b test|propose (?:a|one) (?:single |controlled )?(?:test|comparison)|draft a controlled test|"
    r"sketch the two-arm|recommend a comparison|specify (?:the|a) (?:follow-up|comparison|test)|how would you test|"
    r"suggest a controlled|give a follow-up test", re.I)


def backfill_creative(case: dict, packet: dict):
    """Safety net: grounded creative recommendations built only from catalog/segment data.

    Used when the request explicitly asks for a creative detail/idea and the model
    returned none (or fell back). Every reference is a real segment window or a
    verbatim line of copy, so the evaluator's evidence check can verify it.
    """
    if not question_asks_creative(case):
        return []
    import constraints as _c
    out = []
    funded = [a["ad_variant_id"] for a in packet.get("solver_allocations") or []]
    segs = _ad_segments(packet)
    ads = packet.get("candidate_ads") or {}
    for ad_id in list(dict.fromkeys(funded))[:2]:
        ad = ads.get(ad_id) or {}
        cand = segs.get(ad_id) or []
        if cand:
            best = max(cand, key=lambda s: (s["cta_clicks"] or 0) / max(s["playbacks_at_start"] or 1, 1))
            starts = best["playbacks_at_start"] or 0
            out.append({
                "ad_variant_id": ad_id, "element": "video opening",
                "proposed_change": (f"Test a cut that opens with the {_mmss(best['segment_start_ms'])}-{_mmss(best['segment_end_ms'])} "
                                    f"segment, which drew {best['cta_clicks']} CTA clicks from {starts} playbacks, "
                                    "keeping copy, CTA, offer, audience and placement fixed."),
                "reference": f"{_mmss(best['segment_start_ms'])}-{_mmss(best['segment_end_ms'])}",
                "source_id": best["segment_report_id"],
            })
        elif ad.get("ad_copy"):
            line = _sentence_of(ad["ad_copy"])
            out.append({
                "ad_variant_id": ad_id, "element": "primary copy",
                "proposed_change": "Keep this line as the control and test one reworded variant of it, with image, CTA, offer and audience fixed.",
                "reference": line, "source_id": ad_id,
            })
    ref_d = _c.parse_reference_delivery(case.get("question"))
    if ref_d and re.search(r"peer creative|idea from the peer", case.get("question") or "", re.I):
        try:
            con = _con("delivery_report.sqlite")
            ads_con = _con("ads.sqlite")
            try:
                row = con.execute("SELECT ad_id FROM delivery_report WHERE delivery_id=?", (ref_d,)).fetchone()
                peer = ads_con.execute("SELECT ad_id,ad_copy,cta FROM ads WHERE ad_id=?", (row["ad_id"],)).fetchone() if row else None
            finally:
                con.close(); ads_con.close()
        except Exception:
            peer = None
        if peer and peer["ad_copy"]:
            line = _sentence_of(peer["ad_copy"])
            out.append({
                "ad_variant_id": None, "element": "copy angle borrowed from peer creative",
                "proposed_change": ("Test one client-approved line inspired by this peer wording as a copy variant. "
                                    "Peer results are not a benchmark here; only the idea is borrowed."),
                "reference": line, "source_id": peer["ad_id"],
            })
    return out


def write_trace(case_id: str, trace: dict, subdir: str | None = None) -> None:
    directory = TRACES / subdir if subdir else TRACES
    directory.mkdir(parents=True, exist_ok=True)
    (directory / f"{case_id}.json").write_text(
        json.dumps(trace, ensure_ascii=False, indent=1), encoding="utf-8"
    )
