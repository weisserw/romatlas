# Round 1 redirect handoff

- Input checkpoint: `pass-001`. ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown). Proposed byte changes: 0.
- Status: complete. Map, state, source and toolkit are unchanged.
- Details: [report](redirect/round-1/report.md). Table to apply: [proposals.json](redirect/round-1/proposals.json).

## For the next round
1. **L6, map annotations (ready):** 433 regions, labels and comments only. 18 names or roles are contradicted by the code, 15 entries were corrected here, 181 adopt the source name, and 219 fill missing code roles (8 of these also change the label). After this no code region lacks a comment.
   - Rename region 1216 before 1214: both use `TilesTitleLogo`.
   - `provenance_updates` lists 21 regions whose instructions have now all been fetched, 15 of them in normal play.
   - Region 1015 keeps its label because it holds 16 records.
2. **L7, commentary (ready):** the 16 entries under `source_corrections`, including six raw ROM pointers.

L1-L5 are finished: L2 and L4 verified; L1, L3 and L5 closed.

## Milestones reached
- Natural three-human game: player 3 buzzed, answered correctly and took the board (S12).
- Natural low-score Daily Double: the text comes from $A9B6 (S13).
- Final Jeopardy with three contestants through the winner screen (S16, patched).

No milestone in `scenarios.json` is left unvisited.

## Rejection review
| Claim not accepted | Evidence, and what it rules out | Strongest other reading | Why it stays open |
|---|---|---|---|
| `TextLessThanFive` ($B24B) is used | The natural low-score screen uses $A9B6; no pointer or chained read was found. Rules out use by that screen | Older wording left in the ROM | No consumer exists to test. Text type is certain from its records |
| The uncalled routines are reachable | All dispatch sites and tables were listed; none selects them | Leftovers; $8085 duplicates `LoadTextFont` | Absence of a caller is not proof of dead code. Code type rests on full decoding and joins to known code |
| $83A3 is a live palette table | The only nearby index is 0, 3 or 6 from $839A | Earlier fixed-colour border cycle | Purpose is inferred from the pattern. Data type is safe |
| $BC97 is a ninth base or range end | Portrait numbers stop at 7; the range ends at $B7 | Stray byte | No further constraint is available |

These are questions of purpose. None puts a byte's type in doubt, so no further redirect lead is proposed.

## Toolkit
No new issue. TI-3 still applies to new names.
