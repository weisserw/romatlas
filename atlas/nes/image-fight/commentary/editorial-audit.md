# Final editorial review of pass-001

The [redirect checks](../analysis/redirect/r1-bank/results.md) left the map and internal classification unchanged. This review retained the existing source and inventory as its starting point. The prior source, include and inventory are preserved in pass-001-review. The buildable listing is [source/game.asm](source/game.asm), with [symbols.inc](source/symbols.inc) kept as an include in the reading copy.

## Scope and checks

Reviewed all 744 scaffold entries, covering 40,704 code bytes and 221,456 other classified bytes including header and CHR. The 1,242 unit records partition these entries at physical and evidence boundaries. Multiple fragments can belong to one routine. Each record has a source location and summary. Control-flow checks in the redirect cover the 18,564 instruction starts, 34 inline dispatch tables, 32 audio command returns and 20 embedded video stream addresses. No unknown ranges remain in the supplied map.

* Checked the 302 remaining numeric memory operands by bank, consumer and addressing mode. Replaced them with named constants or field expressions, including the two-byte nametable row addresses, third encounter launch schedule and separate lanes of the second encounter's tile updates. Some table layouts are only known at their access points.
* Corrected player records and comments around grade, decimal score, extra lives and checkpoint state. AwardObjectGrade and AddGrade accumulate up to 100. AwardBossClear combines the score and grade paths. Rechecked branch names against the tested values, including negative spawn-map entries and the active collision source. Added separate records for shared entry points.
* Split display, motion, audio and recorded controller data where the independent checks established boundaries. Explained the stage two zero tile reads, alternate bank nine demo window, repeated motion pointer, raw column sprites and the instruction spanning banks thirteen and fourteen. Named the twenty inline video words from their validated address streams.
* Reviewed ending dispatch and return paths using the shortened run. The first completion leads to special-game text and a new turn. The later-clear path remains a static interpretation. No natural victory, second completion or complete credits playback is inferred.

The [remaining uncertainties](uncertainties.md) distinguish code classification from observed use. This review covers source readability and rebuild fidelity. It does not establish full hardware compatibility or runtime coverage.
