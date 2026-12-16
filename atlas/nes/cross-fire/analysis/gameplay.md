# Gameplay research

Game: **Cross Fire** (Kyugo Boueki, 1990), Famicom/NES, MMC3, 128 KiB PRG / 128 KiB CHR.
Title screen reads "CROSS FIRE / PUSH START BUTTON! / (c)KYUGO 1990" (local frame capture).

## External sources
- Web search (2026-11-29) found almost nothing usable. https://tcrf.net/Cross_Fire_(NES) was
  returned by search and is described as mentioning a hidden level select, but the fetched page
  body contained injected instructions instead of game content; treated as untrusted/unusable.
  No manual/FAQ consulted. All findings below are local and confirmed against this ROM.

## Locally confirmed (this ROM)
- Controls (provisional, from play): D-pad moves, B fires, A jumps; Start starts / skips intro.
- Joypad: $31/$32 = held buttons (P1/P2) read at $C34E; bit order A=1,B=2,Select=4,Start=8,
  Up=$10,Down=$20,Left=$40,Right=$80. $3A = newly pressed P1 buttons.
- Round index: $05C4 (0..5 => ROUND 1..6). Round 1 = "VIETNAM !" (intro screen text).
  Round flow task at bank0 $8000.. ($8182 = round clear: INC $05C4, >=6 => ending JSR $FE19
  then restart at $CAC0; $81B1 = player death: DEC $05C1 lives).
- Lives $05C1 (starts 2), $05C2 = 4 (unknown, set with lives), $39 = game mode (1 = attract demo,
  2 = normal game), $38 = cheat/option flags.
- **Hidden round select cheat (confirmed natural input):** on the title screen enter
  Select, Select, A, B, B, Select, B, Select, A, Start. Bank 6 $8DD2 compares the last 16
  inputs ($0622..) with three 16-byte sequences at bank6 $8E2A; sequence 0 sets $38|=$20.
  Then Start path ($807C) calls $CB00 -> bank2 $81D6 round-select screen: A = next round
  (max 6), B = previous, Start = begin. Sequences 1 and 2 set $38 bit0 (meaning unknown,
  deferred) and both bits respectively.
  - Seq1: Start-less 0C 02 02 02 01 02 04 04 02 01 01 04 08 (count 12): B B B A B Sel Sel B A A Sel Start
  - Seq2: count 13: Sel B Sel B A B B A B B Sel Sel Start
- Attract demo (title idle ~1300 frames) plays a later stage (train level), $39=1,
  $05C4 chosen 2 or 3 depending on $0744.
- Player death / round clear trampolines: $CADB / $CAD2 (task entries, bank 0).
  Bank0 $848F: JMP $CAD2 when player Y ($0357/$0374,x) reaches >= $0100 (round exit).

## Round 2 findings (locally confirmed, artificial state)
- Boss B (round 1): from the round-select start, writing MapCol $4E/$4F and $76/$77 = 118..126 and walking right
  spawns boss B (kind $11) after ~17 steps of 24 frames.
- Boss E (round 4, helicopter): reached by the round-4 auto-scroll end (bank0 $95E3 -> player state $20). Shortcut:
  round4_goodluck +600 frames, write $0300=$20 and $0422=0; the area is rebuilt at MapCol $1F0 with boss E.
- Round 4 natural play with right/jump inputs falls between train cars near MapCol 64-76 (player state 6 = dying).
- Player state $0300 values seen: 0 stand, 2/3/5/7 move/jump, 6 dying, 9 firing, 19/22 intro walk, $20 fade to area.
