# Round 2 redirect handoff

Status: complete. Input: pass-002 (100% classified, 0 unknown) plus commentary round 2. Map, state, source, overlay, toolkit and ROM unchanged.

## Result
No region needs another kind or boundary. Another classification round is not justified. A commentary pass is: two leads correct text and names, and nothing in them moves a byte.

## Leads (analysis/leads.json, all ready)
- `r2-comment-corrections` (medium): 11 comments with current and proposed text. Seven are contradicted by a run-time check; four come from reading the code.
- `r2-object-names` (medium): 8 object names or descriptions that do not fit the pictures, for example the "crate" (a heap of rubble) and the "gun barrel" (a statue).
- `r2-code-evidence-text` (low): six code regions carry the evidence "unreferenced fragment" although only their first bytes are unreferenced. Correct at the next map edit; not worth a round alone.

## Questions
1. EmptyObjectList 5:88EC: no path found reads it in the shaft view. All 304 doors, 7 area exits and 4 callers were checked. One elevator was entered and left by pad (artificial start) with 0 reads; forcing the view gave 10 reads, so the trace works.
2. 4:867A: the reading is right (static). The branch for rooms 5, 8 and 15 cannot run. No effect was found.
3. Claims: 75 checks, 7 contradict the text. Starts are artificial; the list with predicted and seen values is logs/claims.json.
4. Pictures: most enemy and boss names hold; 8 need a change. Not identified: types $12, $14, $15, $16, $22 and the gyrocopter ($3B, $3C). Items were not photographed.
5. Natural progress: pad only from the title, ten rooms of area 0 up to $0F. The bot read RAM to plan and retried from snapshots. It took the wrong exit in $0F; the game did not block it. The full alarm was on from room $02.
6. Weak evidence: groups and what would change them are under Rejection review.

## Rejection review
Details, competing readings and reasons are in analysis/redirect/r2/findings.json (`rejection_review`).

| Accepted claim | Rests on | Would change it |
|---|---|---|
| 18 code fragments without a caller (heads about 112 bytes, by hand count) | legal, complete instructions between known items | a reader of these addresses as data |
| Unread layouts, metasprites, shaft strips, elevator records, text and fade tails (249 bytes) | the format of their neighbours | a pointer with another reader |
| 1:B4C0 (4 bytes), 1:B9AB (2 bytes) generic data | no reader found; the weakest of all | any read access |
| Table ends taken from the next reference | walks that end exactly there | an index range shorter than the table |
| Padding, 194 bytes | constant fill, no reader | a traced read |
| CHR, 131,072 bytes, as Image | the cartridge bus | the game reading CHR as data |

Rejected: the shaft-view over-read, on the paths found. A room load with view 1 would reopen it.

## Not done
- Saving on entry to areas 2 and 5: read in the code only. The exit from room 1:12 could not be used in the test.
- Later areas, bosses and an earned password by ordinary play.
- 4:867A was not watched at run time. Only one elevator was ridden.
- $33 and $34 share the code of $2B; their look was not checked.

## Repeat
From analysis/redirect/r2: `claims_a.py` to `claims_d.py [test]`, `shaft.py ride` or `control`, `static_checks.py`, `objects.py shots NAME.png`, `statue.py`, `looks.py`, `natural.py ROUTE`. They write snapshots and pictures to generated/scratch, which is empty now. The four pictures kept in logs contain game graphics and stay local.
