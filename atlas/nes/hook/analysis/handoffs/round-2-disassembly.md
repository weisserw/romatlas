# Round 2 disassembly handoff

Input: pass-001-final. Output: **pass-002-final** (map sha256 dae5f35fcda281890c27f3c380f388a26a88e86fd72f89c76a3ddd59a84a2d2c), also in
analysis/state.json and maps/current.json. Byte-identical rebuild verified.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Do not use checkpoint `pass-002`: same boundaries and same game.asm, but one wrong evidence sentence in the map.

## Changed regions (complete list)

| ID | File | Length | CPU | Type | Label | Change |
|---|---|---|---|---|---|---|
| 1690 | 129808 | 256 (was 289) | 7:FB00-FBFF | Data | UnusedNoise7_12 | shorter; all other fields unchanged |
| 1739 | 130064 | 32 | 7:FC00-FC1F | Padding | Unused7_12_Fill | new |
| 1740 | 130096 | 1 | 7:FC20 | Data | SoftResetWriteTarget | new |

The other 1737 regions are identical in every field, including ID and label. There are now 1740 regions; the next ID is 1741.

## For commentary

- Carry names by offset. Offsets 130064 and 130096 are new and need a name and a comment; nothing was renumbered.
- In SoftReset the operand `UnusedNoise7_12+288` becomes `SoftResetWriteTarget`. The comment correction is in R1-L5 (round-1-redirect.md, section 2).
- 4:B320 UnusedNoise4_00 is unchanged.

## Lead R1-L4: verified

- `STA $FC20` at 7:C394 is the only absolute operand in all 18763 instructions that points into noise or padding.
- A is 0 at the store, shown statically: StopMusicThunk returns through SelectPrgBank, which shifts the bank number right four times. This agrees with soft-reset.log.
- 38 isolated bytes lie in $FF runs of the unused space. 36 differ from $FF by one bit, 5:B0BF by two, and 7:FC20 by eight, so it is not noise of the same kind.
- $FC00-$FC1F is all $FF, starts on a page boundary and has no reference or observed read.

## Other regions checked, not split

- No other noise or padding byte is the target of an absolute operand. Indirect reads seen in play: 40 bytes at 4:B320 and the two padding bytes 1:AFAD-AFAE, both explained in findings.md.
- $FF runs of 33-59 bytes exist inside UnusedNoise2_06, 2_28, 3_00, 3_06 (two), 4_02, 4_12 (two), 5_05 (two), 5_15 and 7_02. They end in ordinary noise bytes with no reference,
  so a split would only lower the run-length limit for calling a run Padding.

## Left as they are

- Evidence counts and provenance of Code regions still describe the toolkit coverage of round 1 (195 Observed, 310 Static). In 285 of the 310 Static regions
  the redirect simulator fetched at least one instruction. Updating them would rewrite the headers of many regions in the commentary source and mix two coverage sources in one count.
  The current coverage is in redirect/r1-behavior-and-evidence/coverage-summary.log.
- Region 1513 (FillNametable, 115558, 68 bytes) holds two routines: FillNametable, and SoftReset at 115617. The bytes are all Code and the commentary source already has both labels.

Open leads: R1-L5 (commentary, ready), R1-L6 (optional, low priority). No new leads. No toolkit issues found.
