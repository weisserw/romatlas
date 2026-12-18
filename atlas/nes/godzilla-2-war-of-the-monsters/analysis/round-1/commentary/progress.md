# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 completed on pass-001

Reviewed all 765 scaffold entries in physical order, including 622 code spans. [Review records](review.json) contain 1,093 pieces covering 604 named code routines and substantial blocks plus 112 named structures. Records split at phase-1 boundaries, preserving effective bank contexts for code. All 29,848 classified code bytes and 232,291 classified non-code bytes were inspected. Ten unknown spans totaling 21 bytes remain explained and unclassified. No current-source review range is deferred. Editorial acceptance remains pending.

The [source](source/game.asm) names all direct control-flow destinations and uses symbolic operands for memory, mapper ports, indirect pointers and banked table bases. Inline handler lists and vectors use named word entries. Examples include ReadEffectPulseOne (line 1036), ResolveFirstAction (9138), StepScreenBuild (11462), LoadDeploymentPlanes (13981), ChooseScenario (19022) and DispatchInline (19493). These describe effect priority, reel modifiers, screen bands, unit planes, page selection and the return-address dispatch convention. See [uncertainties and redirect checks](uncertainties.md) for the unknown ranges and tentative terms.

An intermediate comparison found a shared alias assigned to different RAM counters in two video commands. Separating the line and rectangle counters fixed the mismatch. The [fresh final rebuild](verification.json) is byte-identical to input SHA-256 f2a21427848abf13109f246bbcbf4f3526cde70dc093172ba6f56b6d0a582c28. Source SHA-256 974bf430e7e38266b760028db32861b2c134b90b3d23a6bd816b32735fc029e2. The [reading copy](reading-after.asm) was refreshed. The scaffold keys, unit boundaries, line locations and coverage of each code span were checked separately. No new toolkit finding or runtime experiment. The frozen map and state remain unchanged.
