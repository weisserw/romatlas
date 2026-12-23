# Round 1 disassembly handoff

ROM classification: 100.00% (524292 / 524304 bytes classified; 12 bytes unknown). Not complete: 12 bytes unknown (three 4-byte trailers).

- Game: King's Quest V (NES, Konami / Sierra), MMC3.
- Checkpoint: pass-002, byte-identical. pass-001 superseded.
- Tables, broad labels and coverage: analysis/progress.md. Evidence and corrections: analysis/investigation.md.
- Code to comment: banks 0, 28, 29, 30, 31 (605 regions, 281 Observed). Start with the VM `$CB35`, NMI `$C003`, IRQ `$C0D0`, unpackers in bank 0, sprite step `$E770`, sound banks 28/29.
- Most game logic is VM bytecode and room scripts, not 6502.
- Ending reached only from artificial state with skipped waits; duel not completed; credits not seen.
- Best next leads: L2 room-script opcodes, L3 bytecode desyncs, L7 container boundaries, L5 sound coverage, L1 trailers.
- Toolkit: 1 confirmed bug, 3 missing features, no blockers (analysis/toolkit-issues.md).
