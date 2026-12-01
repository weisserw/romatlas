# Gameplay research

Game: Dash Galaxy in the Alien Asylum (NES, Data East USA / Beam Software 1989; title text in ROM). CNROM.

## Sources (hypotheses until confirmed locally)
- Manual (archive.org): https://archive.org/download/NESManuals/Dash%20Galaxy%20in%20the%20Alien%20Asylum%20%28USA%29_text.pdf (search snippet only; controls not fully read)
- Wikipedia: https://en.wikipedia.org/wiki/Dash_Galaxy_in_the_Alien_Asylum — rocket-shaped asylum; overhead floors with block puzzles, side-view rooms/elevator shafts; oxygen 0-63; four lives.

## Locally confirmed (pass-001, see analysis/scenarios.json)
- Joypad byte $053e (A=$80 B=$40 Sel=$20 St=$10 U=$08 D=$04 L=$02 R=$01); NES emulator.input takes `buttons` array.
- Level select: on title hold B+Select+Up+Left; Up/Down choose $0553 0..9; Start.
- RAM: floor $0553 (binary, displayed decimal; ending check cmp #$18), lives $0564, oxygen $056a (+ sub-timer $056c),
  room-entry flag $056e, room/floor complete flag $055b, reward counter $00dd (>=$14 shows reward text), NMI hook vector $0533/$0534.
- Shortcuts that worked: $056e=1 enters a side-view room; $055b=1 in a room completes the floor; $0553=$18 + $055b=1 plays the ending.
