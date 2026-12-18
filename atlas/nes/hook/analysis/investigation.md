# Investigation ledger

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). No unknown ranges remain after pass 1.

## Cartridge
MMC1, control $1E: CHR 4K mode, PRG mode 3, bank 7 fixed at $C000, $8000 window switched by `SelectPrgBank` ($FFE2).
Banks 0-6 each carry a copy of the reset/MMC1 stub at $BF64 and their own vectors.

## Questions examined
| ID | Question | Evidence | Outcome |
|---|---|---|---|
| Q1 | Tail of each bank ($xFF noise, 00/FF pages) | No pointer, code or map reference; polarity flips every 256 bytes; not instructions | Generic Data / Padding. Origin (uninitialised memory) is an inference |
| Q2 | Bank 5 $AE2A, pointed to by stage index 15 | No StageRecord uses index 15; target is the noise fill | Dummy stage slot; not a map |
| Q3 | Object types 4-5 -> $9209 in bank 3 | Target lies inside object records | Placeholder entries, target is data |
| Q4 | Eleven well-formed routines without a found caller (1:8ABD, 3:9442, 3:95E5, 3:960F, 6:8077, 6:84A0, 6:8686, 7:CB96, 7:E14E, 7:E1E0; plus bank tail stubs) | Complete decoding between known routines | Code, Static. No claim that they are dead |
| Q5 | 2:9C12 fighter frame | Same 15+15 layout as neighbours; pointer slot 23 goes to $9B04 | Data, unreferenced frame |
| Q6 | 6:87B5-87BA (6 bytes before the driver signature) and the single byte at $xFF9 in each bank | No consumer | Data, meaning unresolved |
| Q7 | 7:F34A-F35E | Equals the last 20 bytes of Palette_F32A after one zero byte | Data, palette remnant |

## Unresolved but not blocking
- Object type handlers are labelled by type number, not by enemy identity (see lead L2).
- Map node 25 ("fight hook") has a stage record but no compass link reaches it.

## Round 1 redirect (attempt redirect/r1-behavior-and-evidence)

Classification is unchanged. One boundary correction is proposed (R1-L4: 7:FB00-FC20 holds noise, padding and the byte the soft reset writes to).

| ID | Question | Evidence | Outcome |
|---|---|---|---|
| Q8 | Does play contradict any code/data boundary? | coverage-summary.log: 17386 of 18763 instruction starts fetched (16203 unpatched) | No. Reads inside Code are explained game slips, not tables |
| Q4 (again) | Routines without a caller | Same coverage; no fetch of any of them | Code, static. Further search is not worthwhile |
| Q1 (again) | Noise at the bank ends | noise-check.log, reader-extents.log | Generic Data. 40 bytes at 4:B320 are read as the map row below the Hook's cove |
| Q9 | The six commentary questions | findings.md B1-B6, B12 | Answered; corrections are in handoffs/round-1-redirect.md |
| Q10 | Claimed game slips | bug-tests.log, fight-ends.log, sound-carry.log | Confirmed, except the SfxStart test, which was not run |
| Q11 | New slips | findings.md B7-B10 | Marker loop one too far, class $FF speed, late flying upload, flame frame not set |

## Round 2 disassembly (pass-002-final)

Classification stays 100.00%. R1-L4 is applied.

| ID | Question | Evidence | Outcome |
|---|---|---|---|
| Q12 | Is 7:FC20 a placed byte? | `STA $FC20` at 7:C394 is the only absolute operand in Code that points into noise or padding. StopMusicThunk ends in SelectPrgBank, which shifts a bank number (0-6) right four times, so A = 0; the byte is $00 too. Of 38 isolated bytes in $FF runs, 36 differ from $FF by one bit, 5:B0BF by two, $FC20 by eight | Own Data region. That it avoids a bus conflict is an inference |
| Q13 | Do other noise regions hide a referenced byte or a run to split off? | Same operand scan and a run-length scan; redirect reads | No other referenced byte. Twelve $FF runs of 33-59 bytes end in ordinary noise and stay in their regions |

## Closing note (supersedes "Unresolved but not blocking" above)

Object handlers now carry identity names (L2 verified); remaining naming doubts are in commentary/uncertainties.md.
