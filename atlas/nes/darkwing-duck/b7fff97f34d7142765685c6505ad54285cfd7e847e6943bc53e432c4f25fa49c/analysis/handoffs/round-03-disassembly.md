# Round 3 - disassembly handoff (pass-003)

- Input pass-002 -> output checkpoint pass-003 (maps/pass-003.json == maps/current.json ==
  analysis/state.json, sha256 c1cc0a49...2a18); validate ok; generate+verify byte_identical=true
  (analysis/pass-003-verification.json). ROM unchanged.
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Kind totals
  unchanged (code 44882, data 86126, padding 80, CHR image 131072).

## Changed regions (8K bank 8, CPU context [8,9,14,15]; kind unchanged = Data/Static)
| physical | CPU | change |
|---|---|---|
| 0x10a1a-0x10ac2 | $8A0A-$8AB2 | region 709 trimmed; spawn-array tail (0.75) |
| 0x10ac3-0x10c66 | $8AB3-$8C56 | new SpawnTemplates, 105x4 (flags/type/anim/hitbox), 0.9 |
| 0x10c67-0x10e0a | $8C57-$8DFA | new SpawnHealth, 105x4 (health + 3 zero), 0.9 |
| 0x10e0b-0x10f0f | $8DFB-$8EFF | generic data 0.75 (zeros, then 32-byte $FF/$00 blocks) |
Removed: regions 875, 710, 876, 711 (old medium "consumer unknown" pieces).
Fixed bank: 0x1f69f-0x1f6a4 ($F68F-$F694, DeadFragment_F68F) confidence 0.5 -> 0.6, evidence text
extended (carry contract). Nothing else changed.

## Leads
- L-021 verified (applied; extent proof re-derived from ROM: max type index 104, 7 lists).
- L-015 record-run part superseded by L-021; L-018 attempt record ($F68F 0.6).
- Observed provenance from r02 boss/ending runs not applied (artificial RAM-patched states);
  still cited in evidence text only.

## For commentary
- commentary/source still calls the record run "consumer unknown" in places: switch it to the
  SpawnTemplates/SpawnHealth labels. Also, scenario notes should call section $11 a "timed room",
  not "boss". Then go to final acceptance (editorial audit). No blockers.
