# Round 2 commentary • pass-002

Compared both frozen artifacts with the pass-002 map and store. Preserved the complete [prior commentary](../analysis/round-1/commentary/) before preparing this baseline. Matched all 1,375 previously classified ranges by physical start, length, kind, evidence and views. Carried prior explanations and entry boundaries forward, revisiting branch and bank dependencies as the former 203 holes acquired classifications.

[Assembly](source/game.asm) and [reading copy](reading-after.asm) cover all 262,160 bytes including the header, PRG 0–15 and sixteen CHR slices. [Review](review.json) includes 1,573 code ranges, 472 data ranges and 16 image ranges. All 2,061 records and 2,480 units are reviewed. Source locations and code unit lengths checked. No deferred ranges. Zero unknown bytes is the separate pass-002 classification result.

Resolved the inline destinations and listed dispatch handlers symbolically. Examples include [DrawGameStatistics](source/game.asm#L9509), [StepActorScript](source/game.asm#L24142), [ChooseTeams](source/game.asm#L35955), [LoadSceneBanks](source/game.asm#L43532) and [EstimateSquareRoot](source/game.asm#L46037). Revised the drawing lists and coordinate tables to avoid implying gameplay order or a specific axis. Many shorter handlers use their selector or observable effect as a name. Numeric CPU operands remain where the alias or role is unclear. See [limitations](uncertainties.md).

[Fresh verification](../analysis/commentary2-verification.json) rebuilt byte-identically with SHA-256 2d0c1e9d60241510dcd40f8a8492680f6cbd232d658ad5461d87e7b5196ce83f. Refreshed reading copy afterward. No toolkit issues found. Final editorial audit reserved for acceptance. The local editing helpers depend on this checkpoint and should not be run over subsequent edits.

## Final editorial acceptance

Applied the [R02 corrections](../analysis/redirect/r02-review/results.md). The historical source line numbers there refer to the pre-acceptance copy. [Opponent selection](source/game.asm#L42005) calls both lists in sequence. Separated the return for opponent seven from [DrawGridColumn](source/game.asm#L9091), corrected row lengths and identified grid positions, team colors, display values and menu game types. The PRG 3 palette guard reads its own RTS byte. See [uncertainties](uncertainties.md) for the resulting reachability limit.

Named the scene timer aliases, 47 four-byte setup records, field transformations and saved map word. Clarified playoff advancement, the actor selector without a length guard, and the two ending routes including [forced expiration](../analysis/redirect/r02-review/end.log). Reworked generated comments on display commands, input, motion, phases, banked calls and other handlers across PRG. Shortened chained labels and eliminated repeated Action prefixes. Preserved earlier reviews and checked all scaffold identities, code unit totals and source references. No deferred ranges or changes to structural classification.

[Final audit](audit.json) passed for 2,061 regions and 2,486 units. The [fresh verification](verification.json) reproduced the original SHA-256 above byte-for-byte and the audit refreshed [reading-after.asm](reading-after.asm). No toolkit issues found.
