# Round 3 commentary handoff

Input pass-003; map unchanged, no new checkpoint. Source: commentary/source, reading copy commentary/reading-after.asm.
Result: byte identical; `commentary.py audit` passed with 1693 regions and 2465 units reviewed. The archive recipe accepts the tree (in memory, nothing written).

## Carry-over
The previous tree is in analysis/round-3/commentary-pass-002 (moved, checksums compared). Fresh baseline from pass-003. 1689 of 1693 regions have the same range; 1013, 1691, 1692 and 1693 were reviewed again.

## Corrections from analysis/round-2/redirect-handoff.md
| No. | Result |
|---|---|
| 1 | Applied at 1:9867, 1:9C60, 1:B705 and 1:B754. The responses confirm it: HitShot and HitDuelShot charge the player without asking who hit the shot. |
| 2 | Applied at 1:9867 and 1:98BA. Cause: scrolling moves every object back one pixel, and the column test accepts two columns. |
| 3 | Applied: table of 192 bytes, StaleCutOperand, StaleStoreByte, ResidueAfterLifeTable. |
| 4 | Applied at 3:B0F7. |
| 5 | Applied at 3:8019. |
| 6 | Applied: uncertainties.md, and the evidence header of source/game.asm (pad only, patched, code only). |

## Acceptance check
Defects found and fixed: commentary/editorial-audit.md. The most relevant are RAM aliases that named the wrong thing in shared scratch bytes. 70 constants were added for numbers with a known role.
New finding: TickAiButtons (4:841D) lets the computer repeat A in every frame; only B must be released first. Read from the code, not run.

## Leads
No misclassification and no map lead. Optional runtime check: log padPressed2 bit 0 in consecutive frames while a think routine asks for A.

## Markdown files
Paths relative to the workspace.
- analysis/gameplay.md
- analysis/investigation.md
- analysis/progress.md
- analysis/redirect/r1-a/notes.md
- analysis/round-1/commentary-handoff.md
- analysis/round-1/disassembly-handoff.md
- analysis/round-1/redirect-handoff.md
- analysis/round-2/commentary-handoff.md
- analysis/round-2/commentary-pass-001/AGENTS.md
- analysis/round-2/commentary-pass-001/progress.md
- analysis/round-2/commentary-pass-001/prompt.md
- analysis/round-2/commentary-pass-001/uncertainties.md
- analysis/round-2/commentary-pass-001/workflow.md
- analysis/round-2/disassembly-handoff.md
- analysis/round-2/redirect-handoff.md
- analysis/round-2/rejection-review.md
- analysis/round-3/commentary-handoff.md
- analysis/round-3/commentary-pass-002/AGENTS.md
- analysis/round-3/commentary-pass-002/editorial-audit.md
- analysis/round-3/commentary-pass-002/progress.md
- analysis/round-3/commentary-pass-002/prompt.md
- analysis/round-3/commentary-pass-002/uncertainties.md
- analysis/round-3/commentary-pass-002/workflow.md
- analysis/round-3/disassembly-handoff.md
- analysis/toolkit-issues.md
- commentary/AGENTS.md
- commentary/editorial-audit.md
- commentary/progress.md
- commentary/prompt.md
- commentary/uncertainties.md
- commentary/workflow.md

Not done: no emulator run; live code of banks 1-4, 6 and 7 was not read in full a second time after round 2. Open meanings: commentary/uncertainties.md.
