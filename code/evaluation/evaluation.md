# Evaluation — HackerRank Orchestrate Dec-26 scored run

- generated_at: 2026-12-13T08:47:49Z
- output.csv: 500 rows for 500 scored requests; header exact: True; LF/UTF-8 without BOM: True
- verdicts: PASS 473 | PASS (warnings) 27 | FAIL 0
- independence: metrics, eligibility, caps, evidence dates and comparison arms are recomputed by `evaluation/reference.py` straight from the SQLite files; the evaluator never imports the agent's metric engine or solver.
- axes: EVIDENCE (ids/cutoff/scope/trace) · REASONING (metrics, claims in comparisons, test design, creative references) · DECISION (eligibility, secondary limit, caps, budget, optimality, coverage of what was asked)
- regenerate: `python code/evaluation/main.py`

## Failure and warning summary

- WARN evidence/creative-inspection: 17 case(s)
- WARN reasoning/analyzed: 8 case(s)
- WARN decision/explain: 2 case(s)
- WARN reasoning/proposed: 1 case(s)

## case_36 — PASS
- plan: ad_09 in scope_1379 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_37 — PASS
- plan: ad_98 in scope_655 $65; ad_98 in scope_656 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_38 — PASS
- plan: ad_67 in scope_329 $145
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_41 — PASS
- plan: ad_147 in scope_140 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_43 — PASS
- plan: ad_41 in scope_333 $160
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_44 — PASS
- plan: ad_50 in scope_1380 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_46 — PASS
- plan: ad_58 in scope_1082 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_47 — PASS
- plan: ad_162 in scope_177 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_48 — PASS
- plan: ad_160 in scope_173 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_49 — PASS
- plan: ad_72 in scope_666 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_50 — PASS
- plan: ad_01 in scope_287 $47; ad_05 in scope_288 $68
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_52 — PASS
- plan: ad_71 in scope_191 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_54 — PASS
- plan: ad_42 in scope_336 $71; ad_41 in scope_336 $89
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_55 — PASS
- plan: ad_47 in scope_338 $60
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_57 — PASS
- plan: ad_28 in scope_1085 $145
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_58 — PASS
- plan: ad_131 in scope_241 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_59 — PASS
- plan: ad_101 in scope_340 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_60 — PASS
- plan: ad_71 in scope_343 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_61 — PASS
- plan: ad_64 in scope_1087 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_62 — PASS
- plan: ad_136 in scope_675 $62
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_63 — PASS
- plan: ad_29 in scope_345 $62; ad_28 in scope_345 $83
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_64 — PASS
- plan: ad_132 in scope_1089 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_65 — PASS
- plan: ad_58 in scope_347 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_67 — PASS
- plan: ad_124 in scope_349 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_68 — PASS
- plan: ad_92 in scope_1092 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_70 — PASS
- plan: ad_92 in scope_351 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_71 — PASS
- plan: ad_201 in scope_1094 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided, decision/test asked -> proposed

## case_72 — PASS
- plan: ad_85 in scope_1097 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_73 — PASS
- plan: ad_135 in scope_1100 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_74 — PASS
- plan: ad_127 in scope_352 $160
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_75 — PASS
- plan: ad_54 in scope_1102 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_76 — PASS
- plan: ad_23 in scope_353 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_77 — PASS
- plan: ad_158 in scope_167 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_78 — PASS
- plan: ad_219 in scope_1104 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided, decision/test asked -> proposed

## case_80 — PASS
- plan: ad_178 in scope_221 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_81 — PASS
- plan: ad_123 in scope_355 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_82 — PASS
- plan: ad_135 in scope_1381 $72; ad_136 in scope_1382 $38
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_83 — PASS (warnings)
- plan: ad_76 in scope_356 $77
- WARN reasoning/proposed: decision_rule does not mention the secondary metric or limit
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_85 — PASS
- plan: ad_97 in scope_213 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_86 — PASS (warnings)
- plan: ad_208 in scope_1106 $160
- WARN evidence/creative-inspection: trace does not show any image/frame being shown to the model
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided, decision/test asked -> proposed

## case_87 — PASS
- plan: ad_12 in scope_360 $65
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_88 — PASS
- plan: ad_01 in scope_289 $81; ad_05 in scope_290 $68
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_89 — PASS (warnings)
- plan: ad_33 in scope_154 $150
- WARN reasoning/analyzed: ab-test_89 finding quotes numbers not found in arm records: [654.0, 655.0]
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_90 — PASS
- plan: ad_09 in scope_683 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_91 — PASS
- plan: ad_58 in scope_313 $83; ad_61 in scope_314 $64
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_93 — PASS
- plan: ad_215 in scope_1108 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided, decision/test asked -> proposed

## case_94 — PASS
- plan: ad_71 in scope_692 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_99 — PASS
- plan: ad_67 in scope_1111 $145
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_100 — PASS
- plan: ad_127 in scope_1383 $95; ad_128 in scope_1384 $65
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_101 — PASS
- plan: ad_101 in scope_1113 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_102 — PASS
- plan: ad_13 in scope_361 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_103 — PASS
- plan: ad_54 in scope_1115 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_106 — PASS
- plan: ad_117 in scope_1118 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_107 — PASS
- plan: ad_156 in scope_160 $160
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_109 — PASS
- plan: ad_61 in scope_366 $67
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_111 — PASS
- plan: ad_140 in scope_370 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_112 — PASS
- plan: ad_172 in scope_204 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_113 — PASS
- plan: ad_58 in scope_311 $45; ad_61 in scope_312 $64
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_114 — PASS
- plan: ad_81 in scope_372 $160
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_115 — PASS
- plan: ad_09 in scope_704 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_116 — PASS
- plan: ad_72 in scope_373 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_117 — PASS
- plan: ad_21 in scope_706 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_118 — PASS
- plan: ad_38 in scope_376 $77
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_119 — PASS
- plan: ad_55 in scope_377 $65
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_121 — PASS
- plan: ad_92 in scope_319 $52; ad_93 in scope_320 $70
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_122 — PASS
- plan: ad_102 in scope_325 $68; ad_101 in scope_326 $71
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_123 — PASS
- plan: ad_176 in scope_217 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_124 — PASS
- plan: ad_114 in scope_381 $72
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_126 — PASS (warnings)
- plan: ad_199 in scope_1120 $145
- WARN evidence/creative-inspection: trace does not show any image/frame being shown to the model
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided, decision/test asked -> proposed

## case_127 — PASS (warnings)
- plan: ad_197 in scope_1122 $145
- WARN evidence/creative-inspection: trace does not show any image/frame being shown to the model
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided, decision/test asked -> proposed

## case_128 — PASS
- plan: ad_09 in scope_133 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_129 — PASS
- plan: ad_25 in scope_383 $70
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_131 — PASS
- plan: ad_09 in scope_1125 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_132 — PASS
- plan: ad_09 in scope_1127 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_133 — PASS
- plan: ad_54 in scope_1130 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_134 — PASS
- plan: ad_148 in scope_142 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_135 — PASS
- plan: ad_61 in scope_384 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_138 — PASS
- plan: ad_21 in scope_295 $58; ad_23 in scope_296 $77
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_139 — PASS
- plan: ad_42 in scope_386 $80
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_140 — PASS
- plan: ad_113 in scope_1133 $145
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_141 — PASS
- plan: ad_101 in scope_387 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_142 — PASS
- plan: ad_127 in scope_1136 $160
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_143 — PASS
- plan: ad_113 in scope_1385 $82; ad_114 in scope_1386 $63
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_145 — PASS
- plan: ad_92 in scope_389 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_147 — PASS
- plan: ad_55 in scope_391 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_148 — PASS
- plan: ad_47 in scope_722 $60
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_149 — PASS
- plan: ad_131 in scope_393 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_150 — PASS
- plan: ad_50 in scope_723 $62; ad_51 in scope_724 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_151 — PASS
- plan: ad_124 in scope_394 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_152 — PASS
- plan: ad_33 in scope_1139 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_153 — PASS
- plan: ad_54 in scope_309 $80; ad_55 in scope_310 $73
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_155 — PASS
- plan: ad_123 in scope_398 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_156 — PASS
- plan: ad_09 in scope_725 $62; ad_11 in scope_726 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_157 — PASS
- plan: ad_98 in scope_1141 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_158 — PASS
- plan: ad_123 in scope_1387 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_160 — PASS
- plan: ad_21 in scope_1144 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_161 — PASS
- plan: ad_92 in scope_208 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_162 — PASS
- plan: ad_75 in scope_1146 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_164 — PASS
- plan: ad_01 in scope_400 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_165 — PASS
- plan: ad_135 in scope_1388 $72; ad_136 in scope_1389 $53
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_166 — PASS
- plan: ad_179 in scope_223 $145
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_168 — PASS
- plan: ad_29 in scope_404 $72
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_169 — PASS
- plan: ad_47 in scope_733 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_170 — PASS
- plan: ad_107 in scope_1149 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_171 — PASS
- plan: ad_68 in scope_1151 $145
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_172 — PASS
- plan: ad_76 in scope_406 $77
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_173 — PASS
- plan: ad_68 in scope_736 $145
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_175 — PASS
- plan: ad_140 in scope_742 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_176 — PASS
- plan: ad_41 in scope_1154 $160
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_177 — PASS
- plan: ad_50 in scope_408 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_178 — PASS
- plan: ad_46 in scope_744 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_179 — PASS
- plan: ad_09 in scope_409 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_180 — PASS
- plan: ad_50 in scope_411 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_182 — PASS
- plan: ad_54 in scope_307 $60; ad_55 in scope_308 $73
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_183 — PASS
- plan: ad_50 in scope_749 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_184 — PASS
- plan: ad_169 in scope_196 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_188 — PASS
- plan: ad_33 in scope_1156 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_189 — PASS
- plan: ad_139 in scope_415 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_190 — PASS
- plan: ad_102 in scope_1159 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_191 — PASS
- plan: ad_118 in scope_757 $75
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_192 — PASS
- plan: ad_201 in scope_1161 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided, decision/test asked -> proposed

## case_193 — PASS
- plan: ad_102 in scope_1164 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_195 — PASS
- plan: ad_127 in scope_1390 $60; ad_128 in scope_1391 $90
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_196 — PASS
- plan: ad_170 in scope_198 $160
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_197 — PASS
- plan: ad_75 in scope_417 $69; ad_76 in scope_417 $86
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_198 — PASS
- plan: ad_81 in scope_1167 $160
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_199 — PASS
- plan: ad_51 in scope_419 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_200 — PASS
- plan: ad_81 in scope_200 $160
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_201 — PASS
- plan: ad_41 in scope_760 $80; ad_42 in scope_761 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_202 — PASS
- plan: ad_09 in scope_421 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_205 — PASS
- plan: ad_63 in scope_1392 $85; ad_64 in scope_1393 $55
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_207 — PASS
- plan: ad_131 in scope_1394 $70; ad_132 in scope_1395 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_208 — PASS
- plan: ad_28 in scope_766 $145
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_209 — PASS
- plan: ad_55 in scope_425 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_210 — PASS
- plan: ad_136 in scope_427 $62
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_211 — PASS
- plan: ad_51 in scope_770 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_212 — PASS
- plan: ad_123 in scope_772 $77; ad_124 in scope_773 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_213 — PASS
- plan: ad_58 in scope_774 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_214 — PASS
- plan: ad_86 in scope_778 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_215 — PASS
- plan: ad_82 in scope_781 $160
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_216 — PASS (warnings)
- plan: ad_195 in scope_1169 $160
- WARN evidence/creative-inspection: trace does not show any image/frame being shown to the model
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided, decision/test asked -> proposed

## case_217 — PASS
- plan: ad_131 in scope_1172 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_218 — PASS
- plan: ad_81 in scope_429 $160
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_219 — PASS
- plan: ad_13 in scope_137 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_221 — PASS
- plan: ad_139 in scope_1396 $75; ad_140 in scope_1397 $40
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_222 — PASS (warnings)
- plan: ad_50 in scope_171 $125
- WARN reasoning/analyzed: ab-test_222 finding quotes numbers not found in arm records: [2845.38, 1441.38]
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_224 — PASS
- plan: ad_97 in scope_1398 $45; ad_98 in scope_1399 $75
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_225 — PASS
- plan: ad_71 in scope_432 $75
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_226 — PASS
- plan: ad_76 in scope_433 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_227 — PASS
- plan: ad_124 in scope_435 $77
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_228 — PASS (warnings)
- plan: ad_199 in scope_1174 $145
- WARN evidence/creative-inspection: trace does not show any image/frame being shown to the model
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided, decision/test asked -> proposed

## case_229 — PASS
- plan: ad_21 in scope_1177 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_231 — PASS
- plan: ad_25 in scope_438 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_232 — PASS
- plan: ad_101 in scope_440 $67
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_233 — PASS
- plan: ad_28 in scope_301 $96; ad_29 in scope_302 $75
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_234 — PASS
- plan: ad_114 in scope_788 $145
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_235 — PASS
- plan: ad_55 in scope_442 $65
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_236 — PASS
- plan: ad_12 in scope_1179 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_237 — PASS
- plan: ad_21 in scope_1181 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_238 — PASS
- plan: ad_97 in scope_444 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_240 — PASS
- plan: ad_135 in scope_1184 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_241 — PASS
- plan: ad_210 in scope_1186 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided, decision/test asked -> proposed

## case_242 — PASS
- plan: ad_97 in scope_1188 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_243 — PASS
- plan: ad_123 in scope_447 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_244 — PASS
- plan: ad_150 in scope_146 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_245 — PASS
- plan: ad_33 in scope_449 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_246 — PASS (warnings)
- plan: ad_207 in scope_1190 $125
- WARN evidence/creative-inspection: trace does not show any image/frame being shown to the model
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided, decision/test asked -> proposed

## case_247 — PASS
- plan: ad_131 in scope_451 $53; ad_132 in scope_451 $67
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_249 — PASS (warnings)
- plan: ad_193 in scope_792 $130
- WARN evidence/creative-inspection: trace does not show any image/frame being shown to the model
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided, decision/test asked -> proposed

## case_250 — PASS
- plan: ad_161 in scope_175 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_251 — PASS
- plan: ad_183 in scope_235 $160
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_253 — PASS
- plan: ad_67 in scope_453 $145
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_254 — PASS
- plan: ad_128 in scope_454 $80
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_255 — PASS
- plan: ad_61 in scope_798 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_256 — PASS
- plan: ad_86 in scope_800 $60; ad_86 in scope_801 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_257 — PASS
- plan: ad_63 in scope_1192 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_258 — PASS
- plan: ad_108 in scope_802 $70; ad_108 in scope_803 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_260 — PASS
- plan: ad_47 in scope_457 $60
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_261 — PASS
- plan: ad_05 in scope_804 $60; ad_05 in scope_805 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_263 — PASS
- plan: ad_61 in scope_459 $67
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_264 — PASS
- plan: ad_24 in scope_1400 $80; ad_25 in scope_1401 $60
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_265 — PASS
- plan: ad_33 in scope_808 $75; ad_34 in scope_809 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_266 — PASS
- plan: ad_54 in scope_810 $65; ad_55 in scope_811 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_267 — PASS
- plan: ad_47 in scope_1194 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_268 — PASS (warnings)
- plan: ad_203 in scope_1196 $130
- WARN evidence/creative-inspection: trace does not show any image/frame being shown to the model
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided, decision/test asked -> proposed

## case_270 — PASS
- plan: ad_102 in scope_812 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_272 — PASS
- plan: ad_11 in scope_463 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_273 — PASS
- plan: ad_50 in scope_1199 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_274 — PASS
- plan: ad_01 in scope_1202 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_275 — PASS
- plan: ad_76 in scope_257 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_276 — PASS
- plan: ad_46 in scope_1204 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_277 — PASS
- plan: ad_139 in scope_1207 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_281 — PASS
- plan: ad_136 in scope_469 $62
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_282 — PASS
- plan: ad_34 in scope_471 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_283 — PASS
- plan: ad_41 in scope_1210 $160
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_285 — PASS
- plan: ad_123 in scope_1213 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_287 — PASS
- plan: ad_72 in scope_1216 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_288 — PASS
- plan: ad_28 in scope_1220 $145
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_289 — PASS
- plan: ad_136 in scope_822 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_290 — PASS
- plan: ad_128 in scope_825 $80
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_291 — PASS
- plan: ad_128 in scope_475 $160
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_293 — PASS
- plan: ad_13 in scope_291 $62; ad_12 in scope_292 $58
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_294 — PASS
- plan: ad_152 in scope_150 $145
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_295 — PASS
- plan: ad_01 in scope_828 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_296 — PASS
- plan: ad_124 in scope_1402 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_297 — PASS
- plan: ad_127 in scope_831 $160
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_298 — PASS
- plan: ad_34 in scope_477 $75
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_299 — PASS
- plan: ad_135 in scope_478 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_300 — PASS
- plan: ad_107 in scope_1223 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_302 — PASS
- plan: ad_117 in scope_229 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_303 — PASS
- plan: ad_33 in scope_1225 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_304 — PASS
- plan: ad_124 in scope_1227 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_305 — PASS
- plan: ad_213 in scope_1229 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided, decision/test asked -> proposed

## case_306 — PASS
- plan: ad_63 in scope_1232 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_307 — PASS
- plan: ad_41 in scope_480 $75; ad_42 in scope_480 $85
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_308 — PASS
- plan: ad_132 in scope_482 $55; ad_131 in scope_482 $65
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_309 — PASS
- plan: ad_38 in scope_484 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_311 — PASS
- plan: ad_132 in scope_486 $60
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_312 — PASS
- plan: ad_67 in scope_838 $145
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_313 — PASS
- plan: ad_81 in scope_1403 $95; ad_82 in scope_1404 $65
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_314 — PASS
- plan: ad_139 in scope_1235 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_315 — PASS
- plan: ad_117 in scope_487 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_316 — PASS
- plan: ad_25 in scope_843 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_317 — PASS
- plan: ad_151 in scope_148 $145
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_318 — PASS
- plan: ad_154 in scope_156 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_319 — PASS
- plan: ad_37 in scope_1405 $92; ad_38 in scope_1406 $63
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_320 — PASS
- plan: ad_117 in scope_1407 $55; ad_118 in scope_1408 $85
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_322 — PASS
- plan: ad_102 in scope_488 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_323 — PASS
- plan: ad_01 in scope_490 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_325 — PASS
- plan: ad_46 in scope_1238 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_326 — PASS
- plan: ad_61 in scope_1240 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_327 — PASS
- plan: ad_86 in scope_492 $60
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_328 — PASS
- plan: ad_117 in scope_1409 $90; ad_118 in scope_1410 $60
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_329 — PASS
- plan: ad_72 in scope_493 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_330 — PASS
- plan: ad_21 in scope_848 $67; ad_23 in scope_849 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_331 — PASS
- plan: ad_85 in scope_1243 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_332 — PASS
- plan: ad_46 in scope_1411 $70; ad_47 in scope_1412 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_333 — PASS
- plan: ad_72 in scope_1413 $85; ad_71 in scope_1414 $50
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_334 — PASS
- plan: ad_23 in scope_850 $67; ad_23 in scope_851 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_335 — PASS
- plan: ad_34 in scope_853 $75
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_336 — PASS
- plan: ad_63 in scope_1246 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_337 — PASS
- plan: ad_149 in scope_144 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_339 — PASS
- plan: ad_50 in scope_498 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_340 — PASS
- plan: ad_113 in scope_854 $145
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_342 — PASS
- plan: ad_101 in scope_860 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_343 — PASS
- plan: ad_82 in scope_500 $160
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_346 — PASS
- plan: ad_93 in scope_504 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_347 — PASS
- plan: ad_155 in scope_158 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_348 — PASS
- plan: ad_33 in scope_506 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_349 — PASS
- plan: ad_25 in scope_507 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_350 — PASS
- plan: ad_81 in scope_1249 $160
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_351 — PASS
- plan: ad_38 in scope_865 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_352 — PASS
- plan: ad_28 in scope_299 $69; ad_29 in scope_300 $75
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_353 — PASS
- plan: ad_107 in scope_867 $70; ad_108 in scope_868 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_354 — PASS
- plan: ad_54 in scope_1252 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_355 — PASS
- plan: ad_187 in scope_248 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_358 — PASS
- plan: ad_140 in scope_509 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_359 — PASS
- plan: ad_117 in scope_1255 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_360 — PASS
- plan: ad_68 in scope_511 $145
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_361 — PASS
- plan: ad_85 in scope_513 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_362 — PASS
- plan: ad_37 in scope_874 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_364 — PASS
- plan: ad_123 in scope_1258 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_365 — PASS
- plan: ad_127 in scope_877 $160
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_366 — PASS
- plan: ad_29 in scope_517 $72
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_367 — PASS
- plan: ad_12 in scope_880 $65
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_370 — PASS
- plan: ad_42 in scope_884 $80
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_371 — PASS
- plan: ad_75 in scope_1261 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_372 — PASS
- plan: ad_118 in scope_886 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_374 — PASS
- plan: ad_33 in scope_305 $88; ad_34 in scope_306 $82
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_375 — PASS
- plan: ad_113 in scope_1415 $82; ad_114 in scope_1416 $48
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_376 — PASS
- plan: ad_205 in scope_1263 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided, decision/test asked -> proposed

## case_377 — PASS
- plan: ad_13 in scope_1266 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_378 — PASS
- plan: ad_175 in scope_215 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_379 — PASS (warnings)
- plan: ad_207 in scope_1268 $125
- WARN reasoning/analyzed: ab-test_379 finding quotes numbers not found in arm records: [1533986461599660.0, 1594766782215046.0]
- WARN evidence/creative-inspection: trace does not show any image/frame being shown to the model
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided, decision/test asked -> proposed

## case_380 — PASS
- plan: ad_21 in scope_521 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_382 — PASS
- plan: ad_107 in scope_525 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_383 — PASS
- plan: ad_85 in scope_1417 $70; ad_86 in scope_1418 $50
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_384 — PASS
- plan: ad_92 in scope_1271 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_385 — PASS
- plan: ad_98 in scope_891 $65
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_386 — PASS
- plan: ad_107 in scope_1419 $80; ad_108 in scope_1420 $60
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_387 — PASS
- plan: ad_81 in scope_892 $160
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_388 — PASS
- plan: ad_216 in scope_1273 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided, decision/test asked -> proposed

## case_389 — PASS
- plan: ad_54 in scope_527 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_390 — PASS
- plan: ad_118 in scope_529 $75
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_391 — PASS (warnings)
- plan: ad_220 in scope_1275 $160
- WARN evidence/creative-inspection: trace does not show any image/frame being shown to the model
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided, decision/test asked -> proposed

## case_392 — PASS
- plan: ad_24 in scope_1421 $80; ad_25 in scope_1422 $45
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_393 — PASS
- plan: ad_144 in scope_129 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_394 — PASS (warnings)
- plan: ad_193 in scope_896 $130
- WARN evidence/creative-inspection: trace does not show any image/frame being shown to the model
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided, decision/test asked -> proposed

## case_395 — PASS
- plan: ad_86 in scope_530 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_396 — PASS
- plan: ad_46 in scope_898 $60; ad_47 in scope_899 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_397 — PASS (warnings)
- plan: ad_208 in scope_1277 $160
- WARN evidence/creative-inspection: trace does not show any image/frame being shown to the model
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided, decision/test asked -> proposed

## case_398 — PASS
- plan: ad_135 in scope_900 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_399 — PASS (warnings)
- plan: ad_123 in scope_233 $155
- WARN reasoning/analyzed: ab-test_399 finding quotes numbers not found in arm records: [4246.6, 2356.6]
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_400 — PASS
- plan: ad_46 in scope_902 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_401 — PASS
- plan: ad_46 in scope_1423 $70; ad_47 in scope_1424 $50
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_402 — PASS
- plan: ad_67 in scope_1425 $52; ad_68 in scope_1426 $83
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_404 — PASS
- plan: ad_67 in scope_1427 $87; ad_68 in scope_1428 $58
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_406 — PASS
- plan: ad_114 in scope_534 $72
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_407 — PASS
- plan: ad_51 in scope_1279 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_408 — PASS
- plan: ad_114 in scope_536 $145
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_409 — PASS
- plan: ad_213 in scope_1281 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided, decision/test asked -> proposed

## case_411 — PASS
- plan: ad_171 in scope_202 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_412 — PASS
- plan: ad_146 in scope_135 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_413 — PASS
- plan: ad_127 in scope_1284 $160
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_414 — PASS
- plan: ad_92 in scope_321 $73; ad_93 in scope_322 $70
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_415 — PASS
- plan: ad_166 in scope_185 $145
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_416 — PASS
- plan: ad_107 in scope_1429 $80; ad_108 in scope_1430 $45
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_417 — PASS
- plan: ad_24 in scope_540 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_418 — PASS
- plan: ad_72 in scope_542 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_419 — PASS
- plan: ad_01 in scope_906 $60; ad_05 in scope_907 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_421 — PASS
- plan: ad_24 in scope_546 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_422 — PASS
- plan: ad_01 in scope_547 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_423 — PASS
- plan: ad_64 in scope_909 $70
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_424 — PASS
- plan: ad_157 in scope_165 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_425 — PASS
- plan: ad_97 in scope_1287 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_426 — PASS (warnings)
- plan: ad_21 in scope_297 $58; ad_23 in scope_298 $77
- WARN decision/explain: money left unallocated but the rationale never says why
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_427 — PASS
- plan: ad_185 in scope_244 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_429 — PASS
- plan: nothing funded
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_430 — PASS
- plan: ad_67 in scope_913 $72; ad_68 in scope_914 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_431 — PASS
- plan: ad_24 in scope_550 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_432 — PASS
- plan: ad_23 in scope_552 $67
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_433 — PASS
- plan: ad_24 in scope_253 $110
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_434 — PASS
- plan: ad_64 in scope_918 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_435 — PASS (warnings)
- plan: ad_220 in scope_1289 $160
- WARN evidence/creative-inspection: trace does not show any image/frame being shown to the model
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided, decision/test asked -> proposed

## case_436 — PASS
- plan: ad_68 in scope_920 $72
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_437 — PASS
- plan: ad_127 in scope_237 $160
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_438 — PASS
- plan: ad_163 in scope_179 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_440 — PASS
- plan: ad_28 in scope_556 $65; ad_29 in scope_556 $80
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_441 — PASS
- plan: ad_47 in scope_921 $60; ad_47 in scope_922 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_442 — PASS
- plan: ad_13 in scope_293 $62; ad_12 in scope_294 $58
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_443 — PASS
- plan: ad_63 in scope_923 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_444 — PASS
- plan: ad_85 in scope_925 $60; ad_86 in scope_926 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_446 — PASS
- plan: ad_102 in scope_323 $51; ad_101 in scope_324 $71
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_447 — PASS
- plan: ad_05 in scope_930 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_448 — PASS
- plan: ad_97 in scope_1292 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_449 — PASS
- plan: ad_173 in scope_206 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_450 — PASS
- plan: ad_128 in scope_933 $160
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_451 — PASS
- plan: ad_50 in scope_1294 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_452 — PASS
- plan: ad_72 in scope_1297 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_453 — PASS
- plan: ad_98 in scope_558 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_454 — PASS
- plan: ad_215 in scope_1299 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided, decision/test asked -> proposed

## case_455 — PASS (warnings)
- plan: ad_216 in scope_1301 $120
- WARN evidence/creative-inspection: trace does not show any image/frame being shown to the model
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided, decision/test asked -> proposed

## case_456 — PASS (warnings)
- plan: ad_195 in scope_1303 $160
- WARN evidence/creative-inspection: trace does not show any image/frame being shown to the model
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided, decision/test asked -> proposed

## case_457 — PASS
- plan: ad_167 in scope_189 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_458 — PASS (warnings)
- plan: ad_159 in scope_169 $125
- WARN reasoning/analyzed: ab-test_458 finding quotes numbers not found in arm records: [3457.72, 1819.72]
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_459 — PASS (warnings)
- plan: ad_24 in scope_1306 $110
- WARN decision/explain: money left unallocated but the rationale never says why
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_460 — PASS
- plan: ad_123 in scope_935 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_461 — PASS
- plan: ad_97 in scope_560 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_462 — PASS
- plan: ad_11 in scope_939 $62
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_463 — PASS
- plan: ad_92 in scope_940 $62; ad_93 in scope_941 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_464 — PASS
- plan: ad_11 in scope_943 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_465 — PASS
- plan: ad_37 in scope_1431 $57; ad_38 in scope_1432 $88
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_466 — PASS
- plan: ad_11 in scope_562 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_467 — PASS
- plan: ad_13 in scope_945 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_468 — PASS
- plan: ad_123 in scope_947 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_469 — PASS
- plan: ad_37 in scope_1309 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_470 — PASS
- plan: nothing funded
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_471 — PASS
- plan: ad_153 in scope_152 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_472 — PASS
- plan: ad_51 in scope_949 $62; ad_51 in scope_950 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_473 — PASS
- plan: ad_38 in scope_952 $77
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_474 — PASS (warnings)
- plan: ad_182 in scope_231 $155
- WARN reasoning/analyzed: ab-test_474 finding quotes numbers not found in arm records: [6749.68, 3725.68]
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_477 — PASS
- plan: ad_13 in scope_568 $57; ad_12 in scope_568 $73
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_479 — PASS
- plan: ad_181 in scope_227 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_480 — PASS
- plan: ad_58 in scope_955 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_481 — PASS
- plan: ad_107 in scope_572 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_482 — PASS
- plan: ad_101 in scope_574 $67
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_483 — PASS
- plan: ad_67 in scope_1312 $145
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_484 — PASS
- plan: ad_63 in scope_957 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_485 — PASS
- plan: ad_46 in scope_1315 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_486 — PASS
- plan: ad_165 in scope_183 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_487 — PASS
- plan: ad_05 in scope_576 $60
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_488 — PASS
- plan: ad_75 in scope_961 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_490 — PASS
- plan: ad_75 in scope_317 $85; ad_76 in scope_318 $78
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_491 — PASS
- plan: ad_132 in scope_964 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_492 — PASS
- plan: ad_124 in scope_967 $77
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_494 — PASS
- plan: ad_09 in scope_1318 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_495 — PASS
- plan: ad_131 in scope_1433 $70; ad_132 in scope_1434 $50
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_497 — PASS
- plan: ad_113 in scope_581 $145
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_498 — PASS
- plan: ad_68 in scope_583 $72
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_499 — PASS
- plan: ad_41 in scope_970 $160
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_500 — PASS
- plan: ad_139 in scope_1435 $75; ad_140 in scope_1436 $55
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_501 — PASS
- plan: ad_164 in scope_181 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_502 — PASS
- plan: ad_01 in scope_1321 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_503 — PASS
- plan: ad_186 in scope_246 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_505 — PASS
- plan: ad_117 in scope_975 $75; ad_118 in scope_976 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_507 — PASS
- plan: ad_37 in scope_586 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_510 — PASS
- plan: ad_132 in scope_590 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_512 — PASS
- plan: ad_11 in scope_980 $62; ad_11 in scope_981 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_513 — PASS
- plan: ad_102 in scope_1323 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_514 — PASS
- plan: ad_93 in scope_983 $62
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_515 — PASS
- plan: ad_72 in scope_1437 $85; ad_71 in scope_1438 $65
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_516 — PASS
- plan: ad_11 in scope_1325 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_517 — PASS
- plan: ad_33 in scope_1328 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_518 — PASS
- plan: ad_127 in scope_594 $160
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_519 — PASS
- plan: ad_24 in scope_984 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_520 — PASS
- plan: ad_12 in scope_596 $60; ad_13 in scope_596 $70
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_521 — PASS
- plan: ad_75 in scope_598 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_522 — PASS
- plan: ad_93 in scope_600 $62
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_523 — PASS
- plan: ad_85 in scope_1439 $70; ad_86 in scope_1440 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_525 — PASS
- plan: ad_108 in scope_601 $70
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_526 — PASS
- plan: ad_97 in scope_990 $65; ad_98 in scope_991 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_528 — PASS
- plan: ad_174 in scope_211 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_529 — PASS
- plan: ad_93 in scope_994 $62; ad_93 in scope_995 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_531 — PASS
- plan: ad_177 in scope_219 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_532 — PASS
- plan: ad_11 in scope_1441 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_533 — PASS
- plan: ad_41 in scope_1442 $60; ad_42 in scope_1443 $90
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_534 — PASS
- plan: ad_131 in scope_1331 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_535 — PASS
- plan: ad_63 in scope_605 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_536 — PASS
- plan: ad_205 in scope_1333 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided, decision/test asked -> proposed

## case_537 — PASS
- plan: ad_55 in scope_996 $65; ad_55 in scope_997 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_538 — PASS
- plan: ad_23 in scope_999 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_539 — PASS
- plan: ad_143 in scope_127 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_541 — PASS (warnings)
- plan: ad_139 in scope_250 $130
- WARN reasoning/analyzed: ab-test_541 finding quotes numbers not found in arm records: [255.5]
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_542 — PASS
- plan: ad_108 in scope_606 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_543 — PASS
- plan: ad_85 in scope_1003 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_544 — PASS
- plan: ad_117 in scope_1006 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_545 — PASS
- plan: ad_98 in scope_608 $65
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_546 — PASS
- plan: ad_29 in scope_1008 $72; ad_29 in scope_1009 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_547 — PASS
- plan: ad_124 in scope_1011 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_548 — PASS
- plan: ad_113 in scope_609 $145
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_550 — PASS
- plan: ad_145 in scope_131 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_551 — PASS
- plan: ad_136 in scope_613 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_552 — PASS
- plan: ad_63 in scope_1013 $70; ad_64 in scope_1014 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_553 — PASS
- plan: ad_139 in scope_615 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_554 — PASS
- plan: ad_114 in scope_617 $145
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_555 — PASS
- plan: ad_64 in scope_619 $70
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_556 — PASS
- plan: ad_28 in scope_1015 $72; ad_29 in scope_1016 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_557 — PASS
- plan: ad_51 in scope_1018 $62
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_559 — PASS
- plan: ad_51 in scope_622 $62
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_561 — PASS
- plan: ad_67 in scope_187 $145
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_562 — PASS
- plan: ad_54 in scope_623 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_565 — PASS
- plan: ad_184 in scope_239 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_567 — PASS
- plan: ad_37 in scope_1025 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_568 — PASS
- plan: ad_09 in scope_627 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_569 — PASS
- plan: ad_51 in scope_1444 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_570 — PASS
- plan: ad_12 in scope_1335 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_571 — PASS
- plan: ad_23 in scope_628 $67
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_572 — PASS
- plan: ad_131 in scope_1337 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_573 — PASS
- plan: ad_113 in scope_1340 $145
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_574 — PASS
- plan: ad_33 in scope_1027 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_575 — PASS
- plan: ad_34 in scope_1029 $75; ad_34 in scope_1030 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_576 — PASS
- plan: ad_61 in scope_1032 $67
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_577 — PASS
- plan: ad_51 in scope_630 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_578 — PASS
- plan: ad_108 in scope_632 $70
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_579 — PASS
- plan: ad_210 in scope_1342 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided, decision/test asked -> proposed

## case_580 — PASS
- plan: ad_82 in scope_634 $160
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_581 — PASS
- plan: ad_67 in scope_1344 $145
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_582 — PASS
- plan: ad_72 in scope_1347 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_584 — PASS
- plan: ad_42 in scope_1033 $80; ad_42 in scope_1034 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_585 — PASS
- plan: ad_118 in scope_1035 $75; ad_118 in scope_1036 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_586 — PASS
- plan: ad_76 in scope_638 $73; ad_75 in scope_638 $82
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_587 — PASS
- plan: ad_58 in scope_1351 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_588 — PASS (warnings)
- plan: ad_219 in scope_1353 $125
- WARN evidence/creative-inspection: trace does not show any image/frame being shown to the model
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided, decision/test asked -> proposed

## case_589 — PASS
- plan: ad_50 in scope_1037 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_590 — PASS
- plan: ad_131 in scope_640 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_591 — PASS
- plan: ad_124 in scope_1039 $77; ad_124 in scope_1040 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_592 — PASS
- plan: ad_75 in scope_315 $69; ad_76 in scope_316 $78
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_593 — PASS
- plan: ad_139 in scope_1041 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_595 — PASS
- plan: ad_71 in scope_1355 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_596 — PASS
- plan: ad_41 in scope_162 $160
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_597 — PASS
- plan: ad_11 in scope_642 $62
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_598 — PASS
- plan: ad_33 in scope_303 $60; ad_34 in scope_304 $82
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_599 — PASS
- plan: ad_58 in scope_1358 $135
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_600 — PASS
- plan: ad_63 in scope_1445 $50; ad_64 in scope_1446 $80
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_601 — PASS
- plan: ad_13 in scope_1361 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_602 — PASS
- plan: ad_131 in scope_1047 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_603 — PASS
- plan: ad_67 in scope_1050 $145
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_604 — PASS
- plan: ad_71 in scope_644 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_605 — PASS
- plan: ad_68 in scope_1053 $72; ad_68 in scope_1054 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_606 — PASS
- plan: ad_50 in scope_1364 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_607 — PASS
- plan: ad_37 in scope_1367 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_608 — PASS
- plan: ad_29 in scope_1056 $145
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_609 — PASS
- plan: ad_140 in scope_646 $65
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_610 — PASS
- plan: ad_123 in scope_1369 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_611 — PASS
- plan: ad_135 in scope_1058 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_612 — PASS (warnings)
- plan: ad_197 in scope_1371 $145
- WARN reasoning/analyzed: ab-test_612 finding quotes numbers not found in arm records: [1700.0, 7200.0]
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided, decision/test asked -> proposed

## case_613 — PASS
- plan: ad_180 in scope_225 $145
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_614 — PASS
- plan: ad_21 in scope_1373 $116; ad_23 in scope_1373 $19
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_617 — PASS
- plan: ad_92 in scope_1066 $125
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_618 — PASS
- plan: ad_41 in scope_1447 $95; ad_42 in scope_1448 $65
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_619 — PASS
- plan: ad_82 in scope_647 $80
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_620 — PASS
- plan: ad_64 in scope_1068 $70; ad_64 in scope_1069 $35
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_621 — PASS
- plan: ad_85 in scope_648 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_622 — PASS
- plan: ad_97 in scope_1070 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_624 — PASS
- plan: ad_117 in scope_1074 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_625 — PASS
- plan: ad_75 in scope_1375 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_626 — PASS
- plan: ad_81 in scope_649 $160
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_627 — PASS (warnings)
- plan: ad_203 in scope_1377 $130
- WARN evidence/creative-inspection: trace does not show any image/frame being shown to the model
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided, decision/test asked -> proposed

## case_628 — PASS
- plan: ad_81 in scope_1449 $60; ad_82 in scope_1450 $90
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_629 — PASS
- plan: ad_76 in scope_1078 $77
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_631 — PASS
- plan: ad_97 in scope_1451 $80; ad_98 in scope_1452 $50
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/test asked -> proposed

## case_632 — PASS
- plan: ad_168 in scope_194 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, reasoning/creative: references verified against segments/copy, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps, decision/creative asked -> provided

## case_634 — PASS
- plan: ad_37 in scope_653 $155
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_635 — PASS
- plan: ad_139 in scope_654 $130
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_638 — PASS
- plan: ad_188 in scope_1453 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_639 — PASS
- plan: ad_188 in scope_1455 $150
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_640 — PASS
- plan: ad_189 in scope_1458 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_641 — PASS
- plan: ad_190 in scope_1460 $120
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_642 — PASS
- plan: ad_107 in scope_1462 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps

## case_643 — PASS
- plan: ad_107 in scope_1464 $140
- checked and passed: schema, evidence/scope: metrics cover exactly the eligible scopes, evidence/ids+cutoff, evidence/trace: retrieval log matches independent scope set, reasoning/metrics: primary+secondary equal independent recomputation, decision/budget reconciles, decision/eligibility, secondary limit, scope+ad+shared caps
