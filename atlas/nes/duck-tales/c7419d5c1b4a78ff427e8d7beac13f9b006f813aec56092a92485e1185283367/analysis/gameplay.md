# Gameplay research

Game identified locally from the title screen (frame capture round 1): DuckTales (Capcom, (C) Disney,
"Licensed by Nintendo of America" -> North American release). Mapper 2, 128 KiB PRG, CHR-RAM.
No online sources consulted in round 1 (not needed for the easy gains taken); all items below are
locally confirmed on this ROM unless marked as hypothesis.

## Confirmed controls/routes (round 1)
- Controller bytes: $14 = new presses, $16 = held (read by $C1AB). Input must be sent as
  `emulator.input {"buttons":[...],"port":1}` (see toolkit-issues TK-001).
- Title (difficulty EASY/NORMAL/DIFFICULT, NORMAL default): hold Start ~3 frames -> Land Select (~120 frames later).
- Land Select menu: THE AMAZON, TRANSYLVANIA, AFRICAN MINES, THE HIMALAYAS, THE MOON. Down moves the cursor,
  **A** confirms (Start does not). Level begins ~240 frames after A.
- In level: Right/Left walk, A jump, B (with Down while airborne) pogo, B on ground = golf swing.
- HUD: $ money, HP, TOTAL, P.(lives), TIME 500 countdown.

## Hypotheses (not yet tested)
- Bosses, the African Mines key/remote requirements and the final Transylvania/Count Dracula Duck return are
  expected later-game milestones; level/position RAM is unknown (investigate in redirect, see scenarios.json).

## Round 2 RAM shortcuts (locally confirmed, artificial)
- Boss room: in a land, write Section $F1 = ExitSection[$D04D][land] (01 03 02 02 05) and player XHi $0730 =
  ExitScreen[$D052][land] (04 05 05 04 04): the section-exit transition runs and the boss room loads (ScrollLock $FB=$FF,
  BossHP $B1=5). Rendering can be inconsistent when the section was not loaded normally.
- Ending: write LandsCleared $A0=$1F and SpecialScene $AC=1 in a land: the main loop runs FinalSequence (tally,
  ending map Land 9, ShowEndingScreen).
