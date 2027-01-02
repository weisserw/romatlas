# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 — pass-002 handoff

The opening line records preparation. Current review is complete. [Prior commentary](../analysis/round-1/commentary/progress.md) preserved before preparing the changed baseline. The current map and state match the frozen copies at SHA-256 f96d7bad52eb2addaee504d5601f05663229d75794801275f0f62bf3d057dc93. Baseline assembly differs only in two Data markers. Verified existing physical slices, layout, execution views and evidence before carrying review forward. Local staging scripts in analysis/notes2 apply only to this revision.

[Inventory](review.json) covers all 684 intervals and 841 units. Checked all source references in game.asm and inspected the longer stretches between explanations, including scene setup, mapper writes and music playback. All 18,490 code bytes and 243,669 classified non-code bytes reviewed, plus the single unknown. No source ranges deferred. Editorial audit pending.

Examples in the refreshed [reading copy](reading-after.asm)

* Lines 807–836 show how both input tables permute the eight serial bits. Checked each single-bit result and corrected the previous nibble description. Raw menu masks at 11789–11796 differ from actor inputs. Lines 11081–11157 trace the action test and return-leg inversion through the sixteen handlers. The R1-ring pair matches the gated masks but has no known reader.
* Lines 8112–8174 follow compressed runs to the four-page write limit and restore the switchable PRG pair.
* Lines 13474–13497 explain effect replacement, the stacked ID, delay lookup and R1-sound uncertainty. Lines 14559–14676 follow the six pointer planes through channel initialization to the R1-vector boundary. BeginPattern at 14133 combines the final two pointers. ScheduleNote at 14226 separates the event delay from tied duration and advances across page boundaries.

[Final rebuild](verification.json) byte-identical with ROM SHA-256 0b663a440961b76675e1078684356bb050368d53d3dfda33a9187af16fdad3aa and source SHA-256 d4378a3df45a72f08ffe4f3b63fcdbd09888ef04d236026945a8f11a8ca4ab79. Reading copy refreshed and checked. [Uncertainties](uncertainties.md) retain R1-sound. No new execution claims, map changes or structural leads.

## Final editorial handoff — pass-002

[Audit](audit.json) passed with a fresh byte-identical verification and refreshed [reading copy](reading-after.asm). All 684 intervals and 845 units reviewed. No deferred editorial work. Final game.asm SHA-256 35f9975ecdc7d16d8a872cf48c6c8bcb80ab1dbe95219e2f7aa0f929c62b8429. The ROM and structural checkpoint are unchanged. Numbered names identify notice and CHR groups. No address suffixes found. Fixed source spacing after the first audit and repeated the complete check.

New audio locations supersede the pre-audit line numbers above. Lines 13436–13468 separate four structures using [consumer bounds](../analysis/redirect/r02-sound/review.md). Collecting the low seven bits of instrument-change tokens in the same 17-selection walk yielded IDs 0 through 11. StartSound at 14602 installs the six pointers. TickAllChannels at 14358 selects the four named records. TestSongLoop at 14469 distinguishes the repeat opcode from unhandled values. BeginPattern at 14166 and ScheduleNote at 14259 resolve each event and advance its cursor. The busy pulse fallback at 13625 uses the opposite comparison to the triangle and noise paths.

[Remaining uncertainties](uncertainties.md) include the unexplained data before SaveMusic and the one unclassified byte at physical 0x1F889. Editorial acceptance does not resolve that byte.
