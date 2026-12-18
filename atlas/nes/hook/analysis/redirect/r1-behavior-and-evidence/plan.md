# Attempt r1-behavior-and-evidence (round 1 redirect)

Input: checkpoint pass-001-final (classification complete, 0 unknown) and the round 1 commentary handoff.
Aims: (A) challenge code/data classification with a method independent of `analysis/tools/trace.py` and
`build_map.py`; (B) answer the open behavior questions and test the claimed game bugs at runtime;
(C) reach the milestones name entry, player 2 turn, and a stage cleared by play.

Prior barrier: the toolkit emulator runs about 30 frames/s untraced and 3 frames/s with complete tracing, so earlier
coverage sampled 1 frame in 25. Changed method: a small separate NES simulator (tools/nes.c, written for this
attempt, scanline PPU, MMC1) that records every opcode fetch, operand fetch and data read of PRG ROM at full speed.
It is cross-checked against the toolkit emulator by comparing CPU RAM on identical input, and cited behavior is
replayed on the toolkit emulator where practical.

Discriminating results:
- A byte fetched as opcode outside Code, or at a position that is not an instruction start of the map: map error.
- A byte read as data inside Code: possible table misread as code.
- Table reads beyond a region's last entry from its own consumer: wrong extent.
- Code regions fetched in unpatched play: natural reachability. In patched runs: execution only.
Stop: when new inputs and stages add no new regions, or a region needs an entry that no writer produces.
