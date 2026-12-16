# Commentary questions for the next redirect

## R002-COMMENTARY-WORLD-ACTION-WRAP

Claim to review: PRG31 physical 254376..254397 (CPU $e198..$e1ad) is intended Code under [unknown,29,30,31]. Current map region 2563 spans physical 254252..254397, Static, primary `milestone-connected-graph.json`, support `call continuation 0xe119`. Commentary preserves that classification and exact bytes.

Primary consumer/source: `commentary/source/game.asm`, `B31_ToggleWorldColumnAction` and `B31_WorldActionWrapFallthroughDecode`; immutable accepted source is `commentary/before/game.asm`. The fixed-bank scan loads `$e198,y` and `$e199,y`, terminates when their OR is zero, compares world/flag bytes and indexes per-column state by record index /4. Its nonmatching path at $e192 increments Y four times, then BNE $e13a at $e196. Only Y wrapping to zero continues into $e198. The accepted interval's tail decodes ASL zero-page $80, exact unofficial NOPs, JSR $800f and RTI. Bank of the $800f destination is unresolved.

Independent constraints to combine: complete zero-terminated record scan, actual record endpoint/sentinel and stride, caller stack contract, explicit wrap-only fallthrough. A legal decode or static successor alone does not establish an intended routine; a consumer-anchored record interpretation can justify data without proving its original serializer. Review the exact decisive bytes/graph, bound the records independently, and distinguish the natural scan exit from the index-wrap counterexample. The $e1a9 lower-bank call must not be followed under an invented bank.

Suggested bounded check: inspect the complete record window starting $e198 through the first zero world pair and next independently supported routine. Compare the static discovery path with the scan's reachable Y domain. Then accept supported data subintervals or retain specifically unresolved executable bounds. No unchanged gameplay replay is needed just to evaluate this inference.

Other retained questions: ending completion latch and supported late-stage transition route remain unresolved; reuse the corrected nonfrozen opponent scenario rather than the rejected stale-bank shortcut. Exact literal tile, enemy, instrument and sample meanings are optional semantic refinements, not current readability omissions.
