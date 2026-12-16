# Investigation ledger

## Round 1 — disassembly (checkpoint pass-001)

### Architecture findings (structural evidence)
- MMC3 PRG mode 1 throughout: all immediate bank-select values written to $8000 have bit 6 set
  ($41/$42/$46/$47/$C0-$C7; scan of every `STA/STX/STY $8000` in PRG). Effective windows:
  $8000=bank 14 (fixed), $A000=R7 module bank, $C000=R6 data bank, $E000=bank 15 (fixed).
  Observed code executes only from slots 0,1,3.
- Bank 14 $8000 FarCall_A000 (A=bank, X/Y=target -> $0214, JSR $802C/$8053/restore), $8016
  FarCall_C000 (via $803B/$8056), $802C/$803B select R7/R6 (shadow $03/$04/$05).
- NMI/IRQ vectors jump through RAM ($8059 JMP ($020A), $805C JMP ($020C)); handlers installed by
  `LDX/LDY #imm; JSR $805F/$8066` — used as static roots in the installing bank's window.
- Dispatch tables: bank 14 $900B (7 words, consumer $8FEA -> JMP ($00B2)); bank 15 $F88A
  (16 words, consumer $F877 -> JMP ($021B)), script-op style handlers.
- Joypad: $80CA/$80E4 (double-read compare), $0208 raw; module copies compute $0546 new presses.
- Race RAM: $0463 lap (BCD), $058F sector counter (qualifying lap at $55 via $EE37 -> $8251),
  $028D race number (0-7), $028E track id ($A3C5 table in bank 13), laps table bank14 $8787,
  $0222 pit flag, per-car laps $005A-$0061/$0261-$0268.

### Classification method and safeguards
- Code: observed opcode fetches (contexts) + offline recursive descent (tools/static.py): stops at
  unofficial opcodes, overlaps, unknown-bank targets ($A000/$C000 from fixed code), JMP indirect.
  No unofficial opcode or overlap was hit along claimed paths. Tiled gaps (exact official tiling
  ending RTS/RTI/JMP with claimed targets) and carved routines (also need a JSR to a known routine
  entry or a PPU/APU store; start must be a gap/ref boundary or follow RTS/RTI) are Static, conf 0.8.
  A misaligned carve ($806E vs $806D; $98CE inside a table) was detected during development and the
  boundary rule added. The $98D0 routine was later observed executing (pit/race traces), which
  confirms the corrected boundary (table $98C8-$98CF is Data, $98D0 Code).
- Data: gap segments split at code operand-reference targets; Data when referenced at start or
  observed as CPU data reads, with zero JSRs to known routine entries and no code tiling.
  Observed data reads were filtered to exclude opcode/operand fetches and interrupt dummy reads.
- Whole banks 0,1,3,4,5,6,8,9,11: never executed; 0 JSRs to known routine entries; no PPU/APU stores;
  banks 4/9/11 observed as data reads; 0/1 have sample-like nibble distributions. Static Data
  (0.75) where unread. Specific formats unresolved (lead L-004).
- Manually inspected Data (conf 0.75): bank 2 $BB6E (1094 B), bank 10 $AE8D (499 B), $B697 (120 B).
- CHR 256 KiB as Image (32 x 8 KiB); padding = $FF tails.

### Residual unknown (2962 bytes)
- Bank 7 (pit-stop module) 2518 B: $A9EB+64, $ADA5+80, $B022+5, $B2FC+61, $B414+971, $B809+757,
  $BC8B+575, $BFB8+5 — mixed code/tables; pit crew actions not exercised (L-001).
- Bank 10 422 B: $ABC1+314, $B1ED+66, $B2A0+4, $B63B+33, $B81E+5 (L-002).
- Bank 15 $F3A9+18, bank 12 $A402+4 (L-003).

### Attempted experiments
- Race finish by lap patch alone ($0463=$12): did not end the race (lap stays; race end waits for
  the field) — superseded by also patching per-car laps (works).
- $0420 patch: palette change only (not lap total). Rejected.
- $058F=$54 in race: no effect ($028A=0 in race; sector rule is qualifying-only).
- Pit entry via $0222=1: pit screen shown but car drives through (too fast). Partial.
- Ending via $028D=7 + all laps $12 at race end: reached "The End" (artificial).

## Round 2 — disassembly pass (input pass-001, output pass-002)

ROM classification: 100.00% (393231 / 393232 bytes classified; 1 bytes unknown).
(Rounded; exactly 99.99975%. Incomplete: $B912 in bank 7 remains unknown.)

### Verification of redirect r1-a1 proposal (independent re-check before map.annotate)
- Every proposed Code range decoded with the toolkit `analysis.decode` and explicit prg_banks
  ([14,7,null,15] / [14,10,null,15]): exact tiling, official opcodes only, each range ends with
  RTS/RTI/JMP or falls into already-claimed code ($BFB8/$B81E -> shared write_mmc3 tail; $B210/$B2A0/
  $B63B -> following claimed code). redirect tools/verify_prop.py re-run: 0 uncovered, 0 straddles,
  0 proposed Data bytes touched by descent.
- Data consumers re-found by bank-aware raw search: $A9EB (ADC #$EB / ADC #$A9 base computation at $AA55 and $AB1A, FadeIn/FadeOut), $ADA5/$ADED
  ($ADDF/$ADC9 LDA,Y), $B41E ($B41A), $BCCF ($BCA0), $BD70 ($BD09/$BD20), $BEBE ($A6FC/$BE6A),
  $B339 table ($B373, index state*2 >= 2 -> effective $B33B), $BB06 ($BA82/$BAA5 Y=$0587,X shared
  with 8-B table $BAFE; $BF11). Bank 10: ShowSecretPages computes $ABDB+32*page ($AD1A/$AD3A);
  SecretNmiStage stores #$AB/#$C1 to $FC/$FB ($AB88/$AB8C); attract script list tail word-referenced
  at $B1CA. Secret palettes contain one $D0 byte (PPU ignores bits 6-7) - still palette data.
- Observation: 573 instruction starts in the new bank-7 code are in redirect observed_pit.json
  (ARTIFICIAL pit scenario; all with bank 7 at $A000). Code regions split into observed/unobserved
  runs: Observed (conf 0.95, artificial noted) vs Static (0.9; 0.8 for caller-less $BFB8/$B81E).
- L-008 corrections applied (Data $B339/$B33A/$BB06 resized; Code $B339-$B33A, $BB0E-$BB25).
- Map after pass: 806 regions; Code 29,767 B; Data 99,628 B; Padding 1,692; Image 262,144.

### Gameplay
- S-010 later tracks: artificial $028D patch at race-over reached the 3rd, 6th and 7th race
  qualifying views (different sky/track colours). Bank sampling only (trace off): no bank 6 mapping
  seen; banks 8/9/12 dominate qualifying. No new unknown bytes were involved; stopped as unproductive.

### Unresolved
- $B912 (bank 7, 1 B): lone RTS-valued byte between RTS $B911 and code $B913. Round-2 decode of
  all bank-7 code views found no branch/JSR/JMP successor or operand targeting it (L-009 blocked).

## Round 3 — disassembly pass (2026-12-02)

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

### L-009 review ($B912, physical 63778, bank 7 at $A000, prg_banks [14,7,-,15])
- Claim reviewed: redirect r2-a1, 1-byte Code (RTS), Static, conf 0.6.
- Independent re-checks:
  - The ROM bytes at $B8C6 start `BD 4B 05 29 40 F0 46` (BEQ -> $B913). The arm ends
    `F0 03 20 DF BD 60` (RTS $B911 is also the BEQ join). Then come $60 at $B912 and `BD 63 05` at $B913.
  - Toolkit analysis.decode gives rts / rts / lda a:$0563,x.
  - idxscan.py B912,9912 was re-run over 13,924 instructions. It found no operand in a bank-7 context
    that can address the byte.
  - watch_b912.json shows that all 1055 reads are RTS dummy reads of PC+1.
- New layout checks (this pass): no other `60 60` pair occurs in classified code. The only other
  non-code island between Code regions in the map (10:$B2C6, 2 B) has a known consumer, so this ROM
  does not otherwise contain unread inline data.
- Decision: **accepted as Code, Static, confidence 0.5** (region 808; views cpu $B912 [14,7,null,15]).
  The decision does not rest on "an unreferenced return opcode" alone, which evidence-policy rules
  insufficient. It rests on these constraints together:
  - Exact bounds are fixed by independently established Code on both sides, inside one routine's span.
  - The byte is a complete official instruction that duplicates the preceding return.
  - Every data role is excluded: no static or runtime reader, no alignment, no uniform fill and no
    table neighbour.
- Remaining weakness: an unread data or pad byte is not disproved, and no runtime test can tell
  dead code from dead data. This is recorded in the region evidence, and the confidence is lowered
  accordingly. Reachability: none known; the byte was never fetched as an opcode; it is not labelled Observed.
  Revisit if a reader of $B912 is ever found.
- Checkpoint pass-003: byte_identical=true, map sha256 fe8c2146dae1a3be58d40079588955bd9571e035e91fc5f0dde0b5bf74175adf.

## Round 4 disassembly — L-010 / L-011 (2026-12-02)
- **L-010 verified** (0 B gain; refinement):
  - Independent read-only check (scratch, since removed): a sequential DecodeRleToPpu walk of bank 6 from
    $0000 gives exactly 17 streams. Each one decodes to 1024 B and the chain ends at $1F9C. Bytes
    $1F9C-$1FFF are all $FF.
  - All 17 starts are consumer pointers:
    - MapScreenLo/Hi/Bank at phys 117713/117720/117727;
    - TrackMapPtr at phys 106512..;
    - SceneParamA/B/C at phys 110980.., where scenes 1-5 point to $18CA/$14FC/$112C/$1332/$1709;
    - DrawCockpitScreens immediates $1AE0/$1C19/$1D21.
  - Result: regions 809-825 with labels Bank06_MapScreen0-6, Bank06_SceneScreen1-5,
    Bank06_CockpitQualTop/Bottom/RaceTop and Bank06_TrackPreviewMap01/2.
  - Five of them are Observed, because every byte was read in the artificial race end. The rest are Static.
  - Banks 0/1: the PCM tables were re-read and tile both banks exactly. Result: regions 826-828
    (Bank00_PcmScene1, Bank01_PcmScene2, Bank01_PcmScene3), Static. Bank 1 has runtime corroboration;
    bank 0 is static via the same consumer.
  - Retry? No. The structure is fully resolved.
- **L-011 verified:** $A253 conf 0.5, label IntroLoneRts, reachability-neutral wording. The $B912
  comment wording is neutralised the same way. The commentary rename is still pending.
  - Retry? No. The code-vs-pad residual cannot be resolved by any runtime test.
- Checkpoint pass-004: byte_identical=true, map sha256 7dbfa44fb240ca0cfc5b6f21482aeb8779af688325947e2aa612b9dc8d5376ee.

## Round 5 disassembly — L-012 (2026-12-02)

- Text-only map corrections; no byte/bound/kind/label/provenance change. Verified against current source:
  PlayScenePcm nibble split (4-bit PCM, regions 826-828); DrawTrackMapScreen's single caller InitIntroScreen
  (bank-12 track intro map, 809-815); SceneScreenBank/Hi/Lo symbol names (809-825); neutral reachability
  wording for 7:$B912 (808). Checkpoint pass-005 byte_identical=true; 100.00% classified, 0 unknown.
  Reachability status of $B912/$A253 unchanged (unknown).
