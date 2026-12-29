# Round 1 disassembly handoff

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

- Checkpoint: pass-001 (maps/pass-001.json, generated/pass-001, analysis/pass-001-verification.json). Byte identical.
- Game: Spot: The Video Game, NES, US (legal screen: Copyright 1990 Arcadia Inc, licensed by Nintendo of America Inc).
- All game code is in fixed bank 7. Banks 0-6 hold LZSS graphics, animation packages, sound (bank 1), tables and a reset stub.

## For commentary
- Read analysis/investigation.md for the formats and analysis/gameplay.md for the rules.
- Labels are per region. Long routines worth splitting: Reset, TitleMenu (also the options loop), BeginDemo (falls into the
  shared game setup at $C9D3), HumanTurn, GameLoop, SearchBestMove, BonusReels, VictoryScreen.
- Routine comments are short and some are empty. Local branch labels and RAM variable names are not done.
- Do not run `classify.py apply` after editing the map; it overwrites labels and comments.

## Open questions, none affecting classification
- Record flag $10 and sound command $9x: exact purpose.
- CaptureClipA and CaptureClipB are named from call sites only.
- Eight routines or jumps in bank 7 have no known caller (list in investigation.md).

## Not done
- Tie on the winner sign and a level 5 computer turn chosen by a real player were not run.
- Coverage is sampled because full tracing is slow (TK-001).
