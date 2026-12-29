# The Simpsons: Bartman Meets Radioactive Man

## Structural result at pass-002

ROM classification: 99.99% (393212 / 393232 bytes classified; 20 bytes unknown).

Terminal incomplete after two rounds. The [current map](../maps/current.json) and [state](state.json) match the [verified checkpoint](pass-002-verification.json) with SHA-256 849b8df1f6b985f19dc7f337aea188de54e35f4e73c003709e269c7d783fb82f. Both store and portable map validation passed. The 2,163 classified regions carry evidence for 64,172 code bytes and 329,040 other bytes, including 131,072 CHR image bytes, 1,144 text bytes and 196,824 data bytes. See [bank totals](pass-002-counts.md).

[Pass 001](pass-001-handoff.md) established the initial classification. The [first redirect](redirect-001-handoff.md) identified R1-PAGES, R1-AUDIO, R1-FIXED, R1-STRIDES, R1-ROUTINES and R1-FIELDS. [Pass 002](pass-002-notes.md) checked all six and corrected boundaries including a random generator within a range read by the audio engine. All six [local lead records](leads.json) are verified. [Redirect 002](redirect-002-handoff.md) found no additional ready proposal. Its [rejection review](redirect/r2-a/review.md) and the [coordinator decision](progress.md) explain the stopping point.

## Exact unresolved locations

Physical hexadecimal file offsets include the header. End offsets are exclusive. The first two PRG slots are switched in pairs, with banks 30 and 31 fixed at the top. Each byte is $60. The previous boundary and independent entry evidence matter because both adjacent returns and non-code instances exist. No generic data or idle callback classification was forced.

| Physical start | End | Physical PRG bank | CPU start | Preceding boundary |
|---|---|---|---|---|
| 01E4B | 01E4C | 0 | $9E3B | JMP |
| 06231 | 06232 | 3 | $A221 | JMP |
| 06A9E | 06AA0 | 3 | $AA8E | DATA |
| 0A557 | 0A558 | 5 | $A547 | RTS |
| 11B91 | 11B92 | 8 | $9B81 | RTS |
| 11FEA | 11FEB | 8 | $9FDA | RTS |
| 121EC | 121ED | 9 | $A1DC | RTS |
| 1329C | 1329D | 9 | $B28C | RTS |
| 13500 | 13501 | 9 | $B4F0 | JMP |
| 249CF | 249D0 | 18 | $89BF | JMP |
| 24D58 | 24D59 | 18 | $8D48 | JMP |
| 25AE3 | 25AE4 | 18 | $9AD3 | JMP |
| 25C27 | 25C28 | 18 | $9C17 | JMP |
| 25CAC | 25CAD | 18 | $9C9C | JMP |
| 25CBA | 25CBB | 18 | $9CAA | RTS |
| 25D1C | 25D1D | 18 | $9D0C | RTS |
| 25D79 | 25D7A | 18 | $9D69 | RTS |
| 383D2 | 383D3 | 28 | $83C2 | JMP |
| 3F2A4 | 3F2A5 | 31 | $F294 | JMP |

Reopen a location if a distinguishing dispatch or stack contract, a supported data span or an independent repeated layout emerges. The unknown pair is outside the seven-color copy. Existing control examples give no consistent rule for assigning the pair or any of the single bytes.

## Execution and verification scope

[Gameplay research](gameplay.md) and [46 scenarios](scenarios.json) distinguish normal play through early encounters from RAM-assisted transitions through six gameplay modes, Brain-O, Continue, the closing screen and credits. The runs recorded 10,827 distinct ROM instruction starts. No natural victory was demonstrated. The second pass used static evidence. Neither rebuilding nor broad gameplay coverage establishes execution of every path.

Local source, assets, maps, captures and investigation history remain in the workspace. No toolkit issues found. See [report](toolkit-issues.md).

## Final commentary acceptance

The [editorial review](../commentary/editorial-audit.md) passed [audit](../commentary/audit.json) on pass-002. All 2,182 regions and 3,173 review records cover the full image, including explicit unknown notes. [Buildable source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm) and [verification](../commentary/verification.json) are current. The byte-identical rebuild matches SHA-256 09916defafbf088a0a8f0e6728f869e42e1035d6eb5bc405af96b705ef048536. Use the [prior reading copy](editorial/commentary-002-reading.asm) for original redirect line numbers. After line 941 add 12 for current locations. See [uncertainties](../commentary/uncertainties.md) for semantic limits.

[Document selection](../archive-options.json) retains the investigation conclusions and handoffs. Only the three superseded instruction copies from round one are marked for omission. No archive or publication was performed.
