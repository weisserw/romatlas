# Handoff: round 1 redirect

Phase complete. Attempt r1-a, input pass-002 (byte-identical). ROM, maps, analysis/state.json and commentary are unchanged.
Classified 262160 of 262160 bytes; unknown complement empty. Proposed change: 24 bytes from data to code. Accepted: none yet.
Methods, results and limits: analysis/redirect/r1-a/plan-and-results.md. Most runs used patched RAM; that file says which.

## Classification proposals (R1-L06)

| Range | Change | Evidence |
|---|---|---|
| 09:ABE4-ABF6, file 0x12BF4, 19 bytes | Data to code, unreferenced | The table at 09:ABD4 is 16 bytes (X is 0, 4, 8 or 12). The code writes the same four attribute cells as 09:ABAE, ends in RTS, and is followed by a pointer table |
| 0A:916A-916E, file 0x1517A, 5 bytes | Data to code, unreferenced | The table at 0A:914A is 32 bytes (8 facings x 4). The code clears $A0 as ClearanceKick does, then RTS, then known code |
| 02:8000-86FF, file 0x4010-0x470F | Optional split, still data | $8000 bank number; $8001-$82FF pitch screen; $8300-$83C0 shared by both screens; $83C1-$86FF overview page |

Use confidence 0.9 for the two fragments. No caller was found, so do not claim that they run.

## Commentary corrections (R1-L07)

Lines are in commentary/source/game.asm. Edit commentary/notes, not the rendered source.

| Symbol (line) | Correction |
|---|---|
| OverviewMap_LeadIn (2986) | Bank number, pitch screen (row 3, column 5) and upper-left overview page |
| OverviewMap_UpperRows (3045), _Left (3080), _Right (3115) | Upper-right, lower-left and lower-right overview pages. Rename to match |
| QueueOverviewColumn (34848), QueueOverviewRow (34937) | The second half of a packet goes back $0800 (column) or $0400 (row) to the neighboring page |
| KeeperParries (23258) | The compared value is always 5, not random: 0B:A791 is LDA $EB1F where JSR was probably meant. Skill 6 or more rebounds low balls, 5 or less pushes them aside |
| ReplaceDismissedB (1646), ReplaceDismissedA (1684) | A dismissed forward is replaced by a midfielder. A dismissed defender is replaced by forward record 13 or 2, because the second search tests X instead of Y (00:850B, 00:8542) |
| FaceBall (22053); uncertainties.md | Six facings only. Both DOWN_LEFT loads are unreachable, so the reported slip never shows |
| Formation433_Zones (10744), LookUpZoneTarget (10569) | Records 16-18 and 32-34 hold $05 for position 5. It is below $10, so the fallback gives a target far off the map |
| PlayerStats_* (35745) | Fourth byte is 0 for all 360 players: filler |
| DebugFlags (603), ColdOrWarmBoot (36537), WarmStart (41036) | Exact pad mask. The flag skips the random gates before computer passes and headers, not before tackles. It survives a warm reset |
| VramQueueKeepPage (360), SelectNameTablePage (37438) | Page selection by CHR bank bit 7 confirmed in a run |
| FinishGroupStage (27978) | 17 or 18 writes observed; the extra teams go to $05FB/$05FC and are lost |
| AnimateConfetti (30905), InitMenu_Trophy (30684) | Confirmed: records 8 to 15 are not initialised |
| LeaveResultScreen (6948) | Confirmed: the minutes stay in $55 at the title, where no split uses them |
| OffsideFoulAttributes (14763), ClearanceVelocitiesB (20015) | Shorter tables, followed by code, if R1-L06 is accepted |
| BracketSlotColumns (27444) | The 16 bytes after it are the numbers 0 to 15 in order |
| notes/chr.txt, pages 0C-1A | 0C-0F kick and jump header, 0E-0F also volley, 10-11 slide tackle and ball control, 12-14 diving header and knocked down, 15-17 overhead kick and unused volley jump, 18-1A throw-in and shoulder charge |

Also update commentary/uncertainties.md where these settle an open point.

## Rejection review

| Candidate claim | Decisive evidence | What it rules out | What remains, strongest alternative |
|---|---|---|---|
| More routines are hidden in PRG data | hidden.py over all data regions; next best hits are envelope steps read by the sound code | Complete routines with official opcodes and valid operands | Shorter or damaged fragments. No boundary evidence, and data has consumers or neighbors that explain it |
| The caller-less routines (R1-L02) are reached by a computed jump | Four indirect jumps, all with resolved tables; no RTS dispatch; each address match explained | Calls from located code | Library code left over from development. This is enough for code, not for reachability |
| CHR pages $28-$2B, $3C-$3F and $7E have a user | No located bank table or immediate load selects them | Selection by located code | Unused art. They are images whoever uses them, so no bytes depend on the answer |
| 0C:87AF has a reader | No indexed operand or pointer reaches it | A located reader | Unused identity table beside BracketSlotColumns. Stays generic data |

No useful test remains for these four. The ready leads are R1-L06 and R1-L07.

## Next step

One short round to apply R1-L06 and R1-L07. No further search is proposed.
Gameplay not run: match type 3 (no located selector) and a cup shoot-out decided by buttons alone.
