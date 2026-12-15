# Five manual data assignments in Metal Mech: Man & Machine

The user explicitly authorized a batch-only exception for at most ten remaining physical bytes. The pass-002 map, current export and saved state each had 1,208 nonoverlapping regions covering 262,155 of 262,160 file bytes. Their complements matched the five authorized offsets exactly. Each row below spans one byte, counting from the start of the iNES header. The CPU addresses apply to the indicated 8 KiB PRG slots in ascending CPU order. A dash leaves that slot unspecified.

| File offset | Decimal | CPU | PRG slots | Prior question |
|---|---:|---|---|---|
| $7C87 | 31879 | $BC77 | 2, 3, 14, 15 | R1-DIR after the track advance jump |
| $7E7C | 32380 | $BE6C | 2, 3, 14, 15 | R1-TICK before the next audio branch target |
| $19E66 | 106086 | $9E56 | 12, 13, 14, 15 | R1-IMPACT between the last landing probe and fall setup |
| $1C84E | 116814 | $C83E | –, –, 14, 15 | R1-DIR after the inline routine returns |
| $1CA2E | 117294 | $CA1E | –, –, 14, 15 | R1-TICK before the corresponding fixed-bank branch target |

All five retain their original value of $60. The [joint review](redirect/r2-joint/review.md) found that every comparable post-jump return in the control group had an independent incoming branch. At these sites the surrounding routines already have complete exits. An extra RTS and an inert retained byte would look alike. The two audio copies share layout, so their agreement cannot settle the question.

The requested map treatment is generic Data with Manual provenance and unknown meaning. Only the user instruction supports these five assignments. No execution, data use, padding convention or original author intent is inferred. The evidence-backed subtotal remains 27,809 code bytes and 234,346 non-code bytes. The manual assignments bring mapped non-code to 234,351 bytes and leave zero unclassified bytes. The [phase record](progress.md) and [editorial review](../commentary/editorial-audit.md) report the independent rebuild and review checks.
