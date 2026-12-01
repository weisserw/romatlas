# Commentary progress

Prepared verified baseline from checkpoint pass-001 (maps/current.json == maps/pass-001.json).

## Method (round 1)
source/game.asm is produced from the frozen before/game.asm by the local overlay tool
commentary/tools/annot.py from the annotation files commentary/annotations/*.txt
(labels, RAM/constant symbols, block and inline comments, forced symbolic operands).
The overlay only adds labels, equates, symbolic operands (identical values and forced
address sizes) and comments, so bytes never change. Rebuild sequence:
  python3 commentary/tools/annot.py farmap   # regenerate far-call target symbols
  python3 commentary/tools/annot.py build    # write source/game.asm
  python3 commentary/tools/review.py         # refresh review.json statuses/units/source lines
  python3 /root/romatlas/scripts/commentary.py verify <workspace>
  python3 /root/romatlas/scripts/commentary.py read <workspace>
Edit the annotation files, not source/game.asm. Unnamed branch targets get automatic names
<Routine>_LoopN / _SkipN / _ReturnN; unnamed data blocks referenced by code get
<Routine>_Data names; references into unknown ranges stay numeric on purpose.

## Bank status (physical 8 KiB PRG banks; offset = 16 + bank*$2000)
| Bank | Status |
|---|---|
| 14, 15 (fixed) | reviewed: all routines named/commented, RAM/hardware symbols |
| 0, 1 | reviewed: game flow, game loop, player states, shots, enemy AI/handlers |
| 2 (+3 data) | reviewed: spawner, aiming math, sound driver; bank 3 boundary note |
| 4, 8, 13 (data) | reviewed: bank banners with role notes |
| 5 | reviewed: data + unreferenced palette editor |
| 6, 7 | reviewed: screens, cutscenes, title/cheats, demo input, ending |
| 9, 10, 11 | reviewed: bosses (template names), enemy projectiles, RNG |
| 12 | reviewed: palettes, score, hit boxes, items |
| CHR, header, vectors | phase-1 comments kept |

All 62 unknown ranges carry a specific note. review.json: all 1344 scaffold entries
status=reviewed with summary and source; 684 routine units plus fragment units for code
entries; editorial_audit left pending (final acceptance only).

## Remaining / deferred
- No remaining current-source readability backlog. Coarser areas: bosses B-G in banks 10/11
  (template names, short comments), boss state routines not read line by line.
- Structural questions recorded as leads L-C1-001..003 (analysis/leads.json).
