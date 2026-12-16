# Round 2 - disassembly handoff

## Scope

One disassembly pass on the round-1 redirect proposals (analysis/handoffs/round-001-redirect.md):
P-1 (L-009), P-3 (L-001 + L-011) and P-2 (L-006). Input: pass-001-final. The baseline was not recreated.
commentary/ was not touched. Gameplay was not replayed: the recorded routes (cheat, two-player, ending) were
already traced in r001-a, and execution cannot settle the remaining bytes.

## Checkpoint and verification

- Checkpoint **pass-002**: maps/pass-002.json, generated/pass-002, analysis/pass-002-verification.json
  (ok=true, byte_identical=true, map sha256 8dcd9cc4...).
- analysis/state.json saved; maps/current.json exported; map.validate and CLI `map validate` both ok.
- input/game.nes sha256 is unchanged.

ROM classification: 100.00% (262153 / 262160 bytes classified; 7 bytes unknown).

The exact figure is 99.9973%. Status: **incomplete**, 7 bytes unknown. The unknown count went from 4 to 7
because of the L-011 correctness fix.

## Per-bank counts (classified / unknown)

| Area | Classified / unknown | Breakdown |
|---|---|---|
| Header | 16 / 0 | |
| PRG bank 0 | 16384 / 0 | Code 574 Obs + 140 Static, Data 15670 |
| PRG bank 1 | 16384 / 0 | Code 696 Obs + 464 Static, Data 15224 |
| PRG bank 2 | 16381 / 3 | Code 2337 Obs + 1452 Static, Data 12592 |
| PRG bank 3 | 16384 / 0 | Code 654 Obs + 280 Static, Data 15450 |
| PRG bank 4 | 16384 / 0 | Code 1523 Obs + 121 Static, Data 14740 |
| PRG bank 5 | 16384 / 0 | Code 62 Static, Data 16322 |
| PRG bank 6 | 16384 / 0 | Code 1512 Obs + 612 Static, Data 14260 |
| PRG bank 7 (fixed) | 16380 / 4 | Code 8142 Obs + 1237 Static, Data 7001 |
| CHR | 131072 / 0 | Image |

Totals: Code 19806, Data 111275, Image 131072, Unknown 7.

## Findings and changes

- **P-1 / L-009 (verified, byte-neutral).** Split $CA7D-$CBB9 into three Data (Static) regions. I re-checked
  each reader against the ROM bytes:
  - **CourseTimeTable** $CA7D, 72 B: `lda $CA7D,y` / `lda $CA7E,y` at $CA6A/$CA70. Extent bound is CourseNumber<$18.
  - **OppScriptStart** $CAC5, 8 B: `lda $CAC5,x` at $C822.
  - **ProgressionScript** $CACD, 237 B: read at $C9C3/$C9CE/$C9E0. The parse ends at code $CBBA.
- **L-011 (verified).** map.remove on Data $C1C4-$C1C5 (id 999) and $E058 (id 1124). Their only support was
  dummy reads (TI-007).
- **P-3 / L-001 (code claim not accepted; now blocked).** The 5 fragments (7 bytes) stay unknown. The full
  rejection review is in analysis/investigation.md (round 2). In short:
  - Each fragment is, or ends in, an unreferenced return or stack idiom placed after a JMP/RTS. The policy
    calls that insufficient structure on its own.
  - The population argument only restates the fragments' position.
  - The carry contract for `clc;rts` is unsupported.
  - No pointer to any fragment was found. The vectors are NMI/IRQ $C003 and RESET $FFBC.
  - Neither reading (code or filler) has a positive discriminator.
- **P-2 / L-006 (verified, no classification change).** Source: cov_s8_ending.json from S-R1-04, an
  artificial route.
  - 8 fully fetched regions (125 B) moved from Static to Observed: 0:$8080, 3:$80D2, 4:$85D2, 7:$CC1C, $CDC5,
    $CF46, $D07A, $D111.
  - 6 partly fetched regions stay Static and now carry fetch-count notes.

## Leads

- Consumed: L-009, L-011 and L-006 (verified), and L-001 (now blocked).
- Produced: none.
- Still open: L-002, L-007 and L-010 (ready, semantic). L-004 is blocked.

## Unresolved (exact unknown ranges, physical)

| Physical | CPU address | Bytes |
|---|---|---|
| 38099-38100 | $94C3-$94C4 (bank 2) | clc;rts |
| 39591 | $9A97 (bank 2) | pla |
| 115156-115157 | $C1C4-$C1C5 (fixed) | cli;rti |
| 122984 | $E058 (fixed) | rts |
| 126023 | $EC37 (fixed) | rts |

These can be reopened only with a positive discriminator: a reader or indexed consumer, a jump that reaches
the bytes, or source-level evidence.

## Deferred

- **Commentary:**
  - Refresh the labels and notes for $CA7D-$CBB9 (now three regions).
  - $C1C4/$E058 are now emitted as raw unknown bytes. Update the "Generic data $E058" and "2 bytes of data
    between routines" notes.
  - Update the notes for the promoted regions.
- **Redirect:** the remaining avenues are semantic only (L-009 other tables, L-004, per-mode RAM roles). Do not
  retry the fragments without a new discriminator.

## Toolkit

New this pass: TI-008, a documentation bug. NES map.annotate needs `id` (0 = new region), but the docs say it
is optional. No blockers. Earlier entries are TI-001..TI-007. See analysis/toolkit-issues.md.
