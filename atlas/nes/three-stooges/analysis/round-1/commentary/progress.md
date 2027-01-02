# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 — pass-001 source review

Initial verified baseline and frozen map and state match the current inputs (SHA-256 a0ac1f1aaf73f3b8b8790f2ae5ea6ea3aa474b108a42ddb4e0ba4ce9d2646426). The pending statement above records preparation only.

Reviewed all 684 scaffold entries, including 531 code spans, the classified data and the three residual spans. [Inventory](review.json) has 841 unit records, splitting routines across provenance boundaries as needed. The local [assembly](source/game.asm) names direct control targets, RAM aliases, actor arrays, audio fields, hardware ports and indexed ROM sources. It preserves CPU views and physical binary slices. All 8,716 instructions (18,490 bytes) and 243,666 classified non-code bytes are covered. No current-source review ranges deferred. Four unknown bytes retain boundary notes. Editorial audit remains pending.

Representative [reading copy](reading-after.asm) checks after integration and refinement

* Lines 3887–4038 follow the actor cursor from the optional horizontal step through rotated duration and vertical motion, argument count and tail dispatch. The command triples above line 4378 list the handlers. Trigger installation and predicate invocation are linked in [uncertainties](uncertainties.md).
* Lines 8099–8165 explain how carry selects the destination, which PRG selector supplies the compressed bytes, how literals and repeated runs consume input, and why the output limit applies even inside a run.
* Lines 13163–13275 trace the NMI timer, one-shot sprite transfer, queue budget, stride flag, wrapped cursor and scroll restoration. QueueInlinePayload at line 5245 handles the caller's return word and changes the byte order of the destination.
* Lines 13970–14110 cover pitch, duration, tied-note lookahead and cursor preservation. ReadPatternToken at line 14162 decodes control bytes separately from note events.

The integrated batch and refined source both passed byte-identical rebuilds. [Latest verification](verification.json) reports ROM SHA-256 0b663a440961b76675e1078684356bb050368d53d3dfda33a9187af16fdad3aa and game.asm SHA-256 e042cb14c91788dd3bb194a1ee9094b5341f32b67d7ba6bc0f4b481de1609d4c. Reading copy refreshed and rechecked. No new execution claims or classification changes. See the uncertainty record for redirect questions. The local analysis/notes1 directory contains first-round working annotations and staging records, not a carry-forward tool.
