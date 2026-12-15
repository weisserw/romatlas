# Pass 003 classification exception

The user explicitly authorized generic Data with Manual provenance for the five physical bytes below, solely for this batch and only if at most ten bytes remained. The complement of pass-002 in both the saved state and the exported map was exactly these five bytes. Offsets include the iNES header. Each range is one byte long. The CPU views identify the surrounding code in the recorded bank context.

| Physical offset | Decimal | CPU view | Prior ambiguity |
|---|---:|---|---|
| $02DB7 | 11703 | PRG 1, $ADA7 | The door transfer jumps away. A comparable street path continues without a spare return. |
| $16916 | 92438 | PRG 11, $A906 | The hall routine already returned. Encounter dispatch gives no independent entry for an empty callback before the next scene. |
| $175F8 | 95736 | PRG 11, $B5E8 | The scene restart discards the call chain. Inventory handling begins at the following byte. |
| $1E156 | 123222 | PRG 15, $E146 | The drawing paths must restore X before returning. A separate entry remains possible. |
| $1E5D1 | 124369 | PRG 15, $E5C1 | The actor path jumps to StopActor. Comparable jumps lack a trailing return and the next routine handles the clock. |

All five values can encode RTS. The [boundary review](redirect/r02-boundaries/result.md) explains why a spare return or separate entry and an inert remnant remain competing interpretations. The [earlier investigation](redirect/r01-tails/result.md) limits the scope of the reference checks. No particular use, entry, execution or data format is established. Manual classification records the user's decision alone. The meanings and the original code-versus-data roles remain unresolved.

The resulting coverage consists of 262,155 bytes classified on evidence and five by exception. The [portable map](../maps/current.json) distinguishes the latter by provenance. See [progress](progress.md) for verification and [editorial review](../commentary/editorial-audit.md) for source coverage.
