# Round 5 — disassembly handoff

- Input pass-004 -> output **pass-005** (verified: ok, byte_identical=true; analysis/pass-005-verification.json).
- ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown). Unchanged.
- **L-012 verified** (map text only). Regions 826-828 now describe packed 4-bit PCM (two nibbles per byte,
  PcmLevels, 4x interpolated DMC_RAW writes). Regions 809-815 now say track intro map screen (TrackId N,
  DrawTrackMapScreen from InitIntroScreen, bank 12). Regions 809-825 now use the SceneScreenBank/Hi/Lo names.
  Region 808 evidence now uses neutral reachability wording. Only evidence/comment fields changed, checked by
  diffing the state against pass-004.
- Commentary todo (L-012 part e): change PcmWaitLoop note GaugeShapePtr -> PcmRate (notes.txt ~957). Remove
  the obsolete bank-0 header sentence about the map's "8-bit" wording and close the uncertainties.md item.
  Then carry the notes to pass-005, rebuild and verify.
- No gameplay. No toolkit issues found (analysis/toolkit-issues.md unchanged). Scratch cleaned.
