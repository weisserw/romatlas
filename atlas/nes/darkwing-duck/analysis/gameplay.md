# Gameplay research

Game identified locally (round 1) from boot screens: "(c) Disney / Produced by Capcom 1992 /
Capcom U.S.A. Inc. 1992 / Licensed by Nintendo", title "Darkwing Duck" (NTSC, MMC1,
128 KiB PRG + 128 KiB CHR). No online sources consulted in round 1 (not needed for the
easy gains below); everything here is a local observation unless marked otherwise.

## Locally confirmed (round 1)

- Controls: Start advances intro/story text pages; on the stage-select map A chooses the
  highlighted stage, then a briefing plays (A advances) and a "YES A BUTTON / NO B BUTTON"
  prompt confirms. In stage: Left/Right walk, A jump, B fire gas gun (from in-stage play).
- Boot: copyright screens, "I am the terror..." intro, motorcycle/bridge/title cutscene;
  title "PRESS START" appears at about frame 2472 after power-on with no input.
- Stage-select map ("WHERE SHOULD WE GO NOW, DW?") is reached from title with Start
  followed by ~7 Start taps through the J. Gander Hooter briefing.
- RAM $31 = current stage index. Natural picks: 0 = bridge (Quackerjack?) and 1 = city
  (Wolfduck, named in briefing). Writing $31=k at the YES/NO prompt and pressing A starts
  stage k: 2 sewer, 3 tower/girders, 4 woods, 5 clouds/bridge girders, 6 ship/water
  (visual identification only; villain names not confirmed).
- RAM $14/$15 new presses, $16/$17 held buttons (joypad routine $C165, bits A=$80,
  Start=$10, Right=$01 as observed).
- PRG bank switch routine $FF55 (A = 16 KiB bank number, writes $FFF0 serially, saves $F1).

## Open hypotheses

- Stage values >= 7 appear to select cutscene/final content (code compares $31 with #$07);
  untested.
- Boss rooms/ending not yet reached; a screen/position RAM shortcut is needed.
