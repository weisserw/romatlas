## Pass 001 disassembly

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

All 110 regions carry structural evidence, 92 labels, no editorial pass yet. All static provenance. Header 16 data. PRG fixed slots [0,1,2,3], physical = CPU - $7FF0. Counts by physical 8 KiB bank (code / non-code / unknown)

- PRG0 $0010 7664 / 528 / 0
- PRG1 $2010 7513 / 679 / 0
- PRG2 $4010 1989 / 6203 / 0
- PRG3 $6010 3436 / 4756 / 0
- CHR0 $8010, CHR1 $A010, CHR2 $C010, CHR3 $E010 each 0 / 8192 Image / 0

Total 20602 code (9178 instructions), 12182 Data, 32768 Image. Natural sampled 1992 starts/4178 bytes, union including artificial 2859 starts/6006 bytes. [Scenarios](../scenarios.json) link CPU start lists and trace summaries. Zero aggregate drops, all detailed events discarded by design (capacity 0), each window cleared before sampling. No natural claim for edited RAM. Initial long trace timed out, replaced with small windows. No incoming leads. No unknown intervals or open structural proposals.

[Baseline](../baseline-verification.json) and [pass-001](../pass-001-verification.json) byte-identical after inspect, map.validate, save/export, checkpoint. Map SHA256 0f68a7006f97c7825afc76581b5cd778d91fa5b88fdd2edfeea522b903ffaf59. [Checkpoint map](../../maps/pass-001.json), [source](../../generated/pass-001/game.asm), [state](../state.json). Structural classification complete, overall work pending full commentary and editorial audit. [Toolkit report](../toolkit-issues.md) — no toolkit issues found.
