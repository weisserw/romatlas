# Round 2 disassembly handoff (pass-002)

## Scope
One disassembly pass consuming ready redirect leads L002, L007 and L008 (analysis/handoffs/round-1-redirect.md).
The input was pass-001. analysis/state.json was restored with map.load and every classification was preserved;
a backup is at scratch/pass002/state.pass-001.backup.json.
- No r1-a experiments were replayed. The saved contexts in analysis/redirect/r1-a/exp_*.json were reused.
- Two new bounded traced runs were made:
  - A natural run of the options screen (scratch/pass002/opt_run).
  - An artificial two-player crash run (scratch/pass002/twop_run).
- Scripts are in scratch/pass002/: cov.py, apply.py, mkplan.py and apply_run.py.

## Checkpoint and verification
- Checkpoint pass-002: maps/pass-002.json, generated/pass-002 and analysis/pass-002-verification.json.
  - ok true and byte_identical true.
  - Map sha256: dc2c3f54290bf94ebfe184d5c0678213e2151b0788888d02cea8ec17e7a14557.
- map.validate is ok and analysis.unknown total is 0.
- The store has 983 regions; pass-001 had 976.

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

Byte kinds are unchanged: Code 36483, Data 225677, Image 262144.

Execution coverage is a separate metric:
- Code/Observed is 24550 bytes in 543 regions; pass-001 had 22532.
- Code/Static is 11933 bytes in 306 regions; pass-001 had 13951.
- The project remains **incomplete**: static-only code and generic-data formats remain, and the commentary and editorial gates are not met.

## Per-bank summary (bytes; unknown 0 everywhere)
| Bank | Classified | Unknown |
|---|---|---|
| header | Data 16 | 0 |
| CHR00-31 | Image 262144 | 0 |
| PRG00 | Data 8192 | 0 |
| PRG01 | Code/Observed 4738, Code/Static 3378, Data 76 | 0 |
| PRG02 | Data 8192 | 0 |
| PRG03 | Code/Observed 2582, Code/Static 1747, Data 3863 | 0 |
| PRG04 | Data 8192 | 0 |
| PRG05 | Code/Observed 1275, Code/Static 328, Data 6589 | 0 |
| PRG06 | Data 8192 | 0 |
| PRG07 | Code/Observed 87, Data 8105 | 0 |
| PRG08 | Data 8192 | 0 |
| PRG09 | Data 8192 | 0 |
| PRG10 | Data 8192 | 0 |
| PRG11 | Data 8192 | 0 |
| PRG12 | Data 8192 | 0 |
| PRG13 | Data 8192 | 0 |
| PRG14 | Data 8192 | 0 |
| PRG15 | Data 8192 | 0 |
| PRG16 | Code/Observed 118, Code/Static 710, Data 7364 | 0 |
| PRG17 | Code/Observed 1630, Code/Static 1364, Data 5198 | 0 |
| PRG18 | Code/Observed 5305, Code/Static 2398, Data 489 | 0 |
| PRG19 | Data 8192 | 0 |
| PRG20 | Data 8192 | 0 |
| PRG21 | Data 8192 | 0 |
| PRG22 | Data 8192 | 0 |
| PRG23 | Data 8192 | 0 |
| PRG24 | Data 8192 | 0 |
| PRG25 | Data 8192 | 0 |
| PRG26 | Data 8192 | 0 |
| PRG27 | Data 8192 | 0 |
| PRG28 | Data 8192 | 0 |
| PRG29 | Data 8192 | 0 |
| PRG30 | Code/Observed 3737, Code/Static 1485, Data 2970 | 0 |
| PRG31 | Code/Observed 5078, Code/Static 523, Data 2591 | 0 |

## Region/label changes (for commentary carry-over)
Code: no boundaries changed. Only provenance, confidence and evidence changed; labels are unchanged.

**Static → Observed.** Each region's evidence text says whether the observation was natural or ARTIFICIAL.
- 67 regions (1694 bytes) are from the r1-a artificial RAM-patched runs.
- 5 regions are from the natural options run:
  - 18:$93B2, 18:$93B7, 18:$93BC and 18:$93C1 (the region runs $93C1-$946E).
  - Bank 17 region id 474.
- 4 regions are from the artificial two-player run: 18:$8D3D, 18:$8E59, 30:$CC6E and 31:$E1FA.

**Partially fetched regions** stay Static. Their evidence now gives fetched/total instruction counts, and gap roots
whose entry instruction was fetched were raised from confidence 0.75 to 0.9.

**3:$A292** keeps confidence 0.75. Only interior instructions were fetched, not the entry, so the r1-a statement
that "$A292 was observed" applies to the body only.

The full list of changed regions is in scratch/pass002/changed_regions.txt:
```
Static->Observed (76): 1:$A1CC(8) 1:$A1DF(6) 1:$A319(17) 1:$AA46(5) 1:$B74B(3) 1:$B762(22) 1:$BD8F(3) 3:$A016(2) 3:$A051(2) 3:$B19F(6) 3:$B1AC(6) 3:$B200(6) 3:$B2F4(9) 3:$B350(9) 3:$B393(8) 3:$B95D(5) 3:$B989(6) 3:$BA04(104) 3:$BEB5(5) 5:$A000(29) 5:$A01D(44) 5:$A049(16) 5:$A366(5) 5:$A41E(2) 5:$A435(16) 5:$A4CB(5) 5:$A5B1(9) 5:$AA9C(2) 7:$ACC0(87) 16:$8197(4) 17:$B4AF(45) 17:$B4EC(133) 17:$B571(21) 17:$B604(2) 17:$B640(34) 17:$BBEE(72,nat) 17:$BC62(12) 17:$BDAD(130) 18:$8560(10) 18:$8601(10) 18:$8619(124) 18:$8855(35) 18:$8969(7) 18:$89C1(163) 18:$8D3D(27) 18:$8E59(4) 18:$93B2(5,nat) 18:$93B7(5,nat) 18:$93BC(5,nat) 18:$93C1(174,nat) 18:$98C4(7) 30:$C4F2(3) 30:$C4FB(3) 30:$C870(20) 30:$C8E8(20) 30:$C9A9(20) 30:$C9BD(20) 30:$CA41(7) 30:$CBC6(27) 30:$CBF2(7) 30:$CC6E(24) 30:$CC86(31) 30:$CCA5(24) 30:$DD41(42) 30:$DE4F(8) 30:$DFB8(4) 31:$E0BF(14) 31:$E1FA(8) 31:$E2DE(8) 31:$E475(2) 31:$E5EB(161) 31:$EFC8(13) 31:$F2EB(11) 31:$F38B(54) 31:$FE40(8) 31:$FEA1(3)

Static kept, evidence/confidence updated (48): 1:$A00E(22,c0.90) 1:$AE9C(34,c0.90) 1:$B037(14,c0.90) 1:$B317(42,c0.90) 1:$B46F(137,c0.90) 1:$B562(13,c0.90) 1:$BBAA(86,c0.90) 1:$BCD1(87,c0.90) 3:$A0F2(99,c0.90) 3:$A292(147,c0.75) 3:$B0DE(26,c0.90) 3:$B2D4(28,c0.90) 3:$B416(137,c0.90) 3:$B4E0(12,c0.90) 3:$B501(59,c0.90) 3:$B62C(97,c0.90) 3:$B68D(112,c0.90) 3:$B7F3(13,c0.90) 3:$B892(27,c0.90) 5:$A059(69,c0.90) 5:$A0DD(8,c0.90) 5:$A183(251,c0.90) 16:$819E(241,c0.90) 17:$B34C(53,c0.90) 17:$B462(77,c0.75) 17:$B62C(20,c0.90) 17:$B910(309,c0.90) 17:$BCD3(60,c0.90) 17:$BE6B(13,c0.75) 17:$BF27(67,c0.90) 18:$8695(378,c0.90) 18:$8973(78,c0.90) 18:$8A64(132,c0.90) 18:$8AE8(270,c0.90) 18:$8D5C(26,c0.90) 18:$8E7B(85,c0.90) 18:$9308(56,c0.90) 18:$9575(369,c0.90) 30:$CB25(14,c0.75) 30:$D366(118,c0.90) 30:$D905(34,c0.90) 30:$D988(50,c0.90) 30:$DC8C(32,c0.90) 30:$DE57(13,c0.90) 30:$DEE9(44,c0.90) 31:$E203(198,c0.90) 31:$E421(49,c0.90) 31:$FD75(52,c0.90)

Data changes:
EDIT id2 phys16 +8192 label=HorizonArtBank0
EDIT id201 phys16400 +8192 label=HorizonArtBank2
EDIT id347 phys32784 +8192 label=HorizonArtBank4
EDIT id435 phys144790 +3 label=PasswordKeyA
NEW phys144793 +5 PasswordKeyB
EDIT id447 phys145530 +9 label=FixedTextA
EDIT id449 phys145558 +7 label=FixedTextB
EDIT id451 phys145584 +5 label=FixedTextC
EDIT id453 phys145608 +3 label=FixedTextD
EDIT id489 phys147007 +30 label=PromotedText
NEW phys147037 +30 DemotedText
EDIT id499 phys147351 +121 label=None
EDIT id555 phys150534 +256 label=HighScoreCredits
EDIT id623 phys155437 +14 label=RankNamePtrs
NEW phys155451 +70 RankNames
NEW phys155521 +4 None
NEW phys155525 +139 None
EDIT id639 phys245776 +320 label=DmcSampleA
NEW phys246096 +513 DmcSampleB
NEW phys246609 +15 None
EDIT id881 phys257782 +192 label=HorizonViewTable
```

**Data.** All data regions keep kind Data and Static provenance.

New labels:
- HorizonArtBank0, HorizonArtBank2 and HorizonArtBank4: the whole of banks 0, 2 and 4.
- HorizonViewTable: 31:$EEE6.
- HighScoreCredits: 18:$8BF6.
- RankNamePtrs: 18:$9F1D.
- RankNames: 18:$9F2B (new region).
- PasswordKeyA: 17:$B586.
- PasswordKeyB: 17:$B589 (new region).
- FixedTextA to FixedTextD: 17:$B86A, $B886, $B8A0 and $B8B8.
- PromotedText: 17:$BE2F.
- DemotedText: 17:$BE4D (new region).
- DmcSampleA: 30:$C000-$C13F.
- DmcSampleB: 30:$C140-$C340 (new region).

New unlabeled generic regions:
- 18:$9F71-$9F74: the 'AL' residue.
- 18:$9F75-$9FFF: $BE/$F0 fill.
- 30:$C341-$C34F: zero fill.

The evidence of bank-17 tail $BF87-$BFFF was updated.

The commentary notes for these blocks ("no reader found") should cite the consumers now recorded in the map evidence.

## Lead outcomes (analysis/leads.json)
- **L002: verified/applied.** See above.
  - Static callers were re-checked in the ROM:
    - 1:$B3D5 is an RTS table.
    - Bank 5 has 11 `jsr $A0DD` sites.
    - 18:$95EE does `jsr $B62C`.
    - 17:$BC0E-$BC33 install the 18:$93xx stubs per GameMode.
  - 17:$B462, 17:$BE6B and 30:$CB25 are still callerless. Their static evidence is kept and a note was added.
- **L007: verified/applied after an independent check of every consumer.** The DMC entry at $CA71 was re-derived:
  - The carry-in only affects $C9.
  - Sample A is $C000 plus 721 bytes; sample B is $C140 plus 513 bytes.
  - These extents are computed, not runtime-verified.
- **L008: partially applied.** The map has the 93B2-93C1 callers and the natural observation.
  - The name and note corrections are commentary-layer work and are pending.
  - 18:$89C1 is the pilot-code display, not PromotionScreen; the map label stays B18_Sub_89C1.
  - Screen 7 is the shared banner.
  - Also pending: the decoy/gun readings, the "no game ending" fact, and the fact that $800F runs with bank 18.
- L001 and L006 were verified earlier. L003, L004 and L005 stay open, with no new evidence.

## Gameplay this pass (analysis/scenarios.json)
- **Options GameMode cycling (natural, 308 traced frames).**
  - Executed DrawGameModeText's dispatch and the 18:$93B2-$946E stubs with prg_banks [18,17,30,31].
- **Two-player alternation (artificial).**
  - Recipe: precrash.json, write $0110=3, crash, then press A/Start; 1070 traced frames.
  - Executed the PlayerStatusScreen two-player paths.
  - The gain was small (63 bytes newly Observed), so gameplay was stopped.
- A natural two-player game started from the options screen was not attempted.

## Unresolved questions
- 306 Code/Static regions (11933 bytes) are not fully observed; 42 of them were partially fetched (fetched/total counts are in their evidence).
- 17:$B462, 17:$BE6B and 30:$CB25 have no caller.
- The DMC sample extents have not been checked at runtime. Recipe: trace $4012/$4013 writes after sound command $1A or $0C.
- Formats of generic data banks 6, 14, 15 and 19-25, and bank 16's map tables, are unknown (L003, L004 and L005).

## Deferred work
- L008 commentary edits: the round-2 commentary phase should apply them.
- A Read trace of horizon bank 4.
- Natural two-player play and the true pause screen.

## Toolkit issues
No new issues. TK-001 (confirmed bug: the input `buttons` array), TK-002 and TK-003 (missing features: discovery stops
at JSR/indexed stores; tracing cost) and TK-004 (minor: framebuffer after snapshot import) are unchanged and not
blocking. See analysis/toolkit-issues.md.
