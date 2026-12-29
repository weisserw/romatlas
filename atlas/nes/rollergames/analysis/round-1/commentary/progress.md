# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round one, fixed banks

Prepared against pass-001 and reviewed header, all CHR and PRG 14/15. The shared symbols cover camera debt, terrain cache, sprite arrays, mapper and split timing. Two spare return candidates remain unexplained. Batch verify passed, source hash prefix 0b290e11. Remaining PRG 0 through 13 (file $10 through $1C00F inclusive), including cross-bank dependencies and two more unknowns. Local editing records in analysis/notes preserve the label and prose assignments keyed by physical bank and CPU view.

Reviewed PRG 2–4, 8/9, 11 and 13, covering stage data, sprite expansion, health display, band transitions and music continuations. Verified byte-identical, source prefix 65545126. Pending PRG 0/1, 5–7, 10, 12.
Reviewed PRG 12 including music, direct effects, shared pulse ownership, DMC and phrase loops. Verified byte-identical, prefix 8adb8281. Pending PRG 0/1, 5–7 and 10.
Reviewed PRG 10 presentation and ending steps including layout twelve initialization. Verified byte-identical, prefix 69832476. Pending PRG 0/1 and 5–7.
Reviewed PRG 5, including gates, timed block edits, platform bounds and moving hazards. Verified byte-identical. Pending PRG 0/1, 6/7.
Reviewed PRG 0/1 stage and enemy behavior, layout pointers, split barrages and projectile arcs. Verified byte-identical, prefix 98d3fcf9. Remaining PRG 6/7 ($C010–$1000F), shared RAM refinements, final verification and reading copy.
Reviewed PRG 6 player movement, clock, both controller models, contact tests, arena combat and the unknown boundary bytes. Verified byte-identical, prefix 2e35ab21. PRG 7 ($E010 through $1000F), cross-references and handoff checks remain.

## Round one handoff

Reviewed PRG 7 attack selection, special opponents, encounter gates and ending transitions. The complete listing now covers PRG 0–15, CHR 0–15, header and four boundary notes. Resolved a duplicate gate label during assembly. The all-bank build passed at f0a6d501. Refined overlapping RAM aliases (including platform travel, portraits, attack flags and sprite workspace), constants, table columns and split routine records. No classified range remains pending in this source.

[Final verification](verification.json) passed byte-identically with game.asm SHA-256 07c49eac66333be24a6f153bb3585de7cb52e9c2a836d6347acbf99c29c3a0e6. [Reading copy](reading-after.asm) refreshed after verification. [Inventory](review.json) includes 1,256 reviewed scaffold entries and 1,381 distinct named units split into 1,996 records at region boundaries. Checked every source location and assembled unit length against the associated scaffold intervals. The records cover all 262,156 classified bytes. Unknown entries retain their original status as physical unknowns with reviewed boundary notes. Editorial acceptance remains pending. The frozen map and state match the live copies at 07e1a5e159eb8ec0bb8aca35f4e2c9f5856a834083990141b4d4257ff9150347.

For future work use [source](source/game.asm) as the maintained listing. Local files under analysis/notes capture this pass's symbol and explanation assignments for reference only. The helper assumes this exact original scaffold and instruction layout and cannot safely apply to future revisions. No new emulator evidence was needed. See [uncertainties](uncertainties.md) and [toolkit report](../analysis/toolkit-issues.md). No toolkit issues found.

## Final editorial acceptance after redirect r01

Retained the [earlier verification](../analysis/notes/verification-before-editorial.json), review credit and source line positions on unchanged pass-001. Updated stage clock and music names, controller and dispatch aliases, inline table descriptions, mapper selection, the final wave's zero-index spawn and the four unknown notes against the [redirect evidence](../analysis/redirect/r01/review.md). Checked longer routines for short or conflicting explanations and all recorded source references for validity. The first audit exposed two comments displacing return instructions before the fixed-bank unknowns. Restored both instructions and relocation directives from the prior verified listing and checked line alignment across all 28,921 lines before rebuilding.

[Final audit](audit.json) passed with 1,256 reviewed entries and 1,996 reviewed unit records. [Fresh verification](verification.json) was byte-identical and [reading copy](reading-after.asm) refreshed. Source SHA-256 430ee2fb7d1090b60b5a94239e85379de655c5d730dcf2465aca1347344c172c. Editorial review is complete for the current source. Four structural unknowns remain unchanged. No toolkit issues found.
