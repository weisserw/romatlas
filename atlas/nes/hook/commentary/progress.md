# Commentary progress

Baseline checkpoint pass-002-final. Status: complete for the current source, final audit passed.

## Round 2

- Fresh baseline with 1740 regions; all reviewed, including 505 of 505 code regions. The round 1 commentary is kept
  in `analysis/round-1/commentary/`, its tools and data in `analysis/round-1/commentary-tools/`.
- New regions: 7:FC00 fill and 7:FC20 SoftResetWriteTarget, which is now the operand in SoftReset.
- All corrections and additions of lead R1-L5 were applied; each was checked against the code and the logs.
- The whole source was read again. What that changed is listed in editorial-audit.md.
- Renamed: the cave creature is InitCaveSpider / UpdateCaveSpider / CaveSpiderFrames, the hanging ball is
  InitHangingAcorn / UpdateHangingAcorn, the map picture tables are WhaleSpawnX / WhaleSpawnY / WhaleFrames, the plank
  scene has HookPauses, PeterFalls, ContinueLookFrames and SplashSprite_0 to 7, and the global pirate branch labels
  now start with Pirate.
- New constants: OBJ_PIRATE_FALLER, OBJ_PIRATE_JUMPER, TILE_CURRENT_RIGHT.
- `apply.py` rewrites only the region entries of review.json, so the editorial audit status survives it. A new
  `prepare` resets it.

## Round 1 (numbers as of that round, baseline pass-001-final)

- Scope: all 1738 regions. All 505 code regions (42234 bytes, banks 0-7) were read instruction by
  instruction, named and given a purpose comment. All branch targets are named.
- Data: structures read by code have individual descriptions. Frames, patterns, sequences, pictures and
  map nodes are members of numbered sets; their short descriptions come from the pointer tables that own
  them and were generated per set, not written one by one.
- RAM, object fields, hardware registers and constants are symbols; no PRG operand outside immediates is
  numeric, except the page addresses in ClearRam. See the follow-up below for immediates.
- Working form: `analysis/tools/commentary/data/*.txt` holds names and comments by bank and address.
  `apply.py` regenerates `commentary/source/game.asm` and `review.json` from it and `commentary/before`.
  Edit the data files, not the generated source, then run apply.py and `commentary.py verify`.
- Object identities come from rendering the metasprites (`sheet.py`, output in `analysis/scratch`) and
  from behavior. Nothing was run in the emulator during that phase.
- Verification: byte-identical after every batch and at handoff; no address-like symbol definitions.
- Open points: see uncertainties.md.

## Follow-up: immediates and notes inside routines

- Named immediates now cover stage numbers, object types, phases, variants, frames, shapes, results, songs,
  sounds, items, pad and PPU bits, fight sides and attacks. `data/const.txt` holds the rules. Each is tied to a
  bank range and a field, so a name is never applied on its value alone.
- Symbolic / raw before: load 540/1884, logic 95/306, arithmetic 34/562, compare 152/423.
- Symbolic / raw now: load 1029/1395 (626 of them zero), logic 152/249, arithmetic 73/523, compare 380/195.
- Left numeric: counts, timers, distances, speeds, pixel offsets, probe columns and rows, loop limits,
  booleans, animation masks, carry additions, and zeros that clear several unrelated fields at once.
- 432 inner notes in 210 of 505 code routines (before: 57 in 40). Of the 100 routines with more than 60
  instructions, 10 have none: 7 copies of the reset stub, two plain screen setups (DrawSplash, TitleScreen)
  and QueueLeftAttributeColumn, which mirrors its annotated right-hand twin.
- The FightPortrait pictures were rendered and their descriptions corrected.
- `imms.py` lists the remaining raw immediates by field or by bank range.
