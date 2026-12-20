# Impossible Mission II · classification and evidence

Pass-003 covers all 131,088 physical bytes, including the iNES header. The prior investigation supports 131,086 bytes. The user explicitly authorized a batch exception to structural proof for exactly two bytes. The verified complement of pass-002 was `[[20675,1],[27469,1]]` in decimal file offset and length pairs. Both are $60 in PRG view [0,1,2,3]. Each is recorded as generic Data with Manual provenance and unknown meaning.

| Offset | Bank | CPU | Remaining ambiguity |
| --- | --- | --- | --- |
| 20675 ($50C3) | 2 | $D0B3 | Facing paths already converge on the preceding return. The apparent address word crosses two music instructions. |
| 27469 ($6B4D) | 3 | $EB3D | The digit loop jumps back before this byte. The stack adjustment in RequireDigit resumes elsewhere. |

An isolated RTS or intervening data still fits each location. Other empty handlers have independent branch or dispatch evidence. Neither byte has an established consumer, padding role or execution claim. The [rejection review](redirect/r2/review.md) remains the basis for this uncertainty. The annotations change coverage only. Byte-identical rebuilding verifies fidelity and cannot resolve the ambiguity.

See the [phase record](progress.md), [commentary review](../commentary/progress.md) and [remaining semantic uncertainties](../commentary/uncertainties.md). Execution coverage is limited to the [recorded scenarios](scenarios.json), including artificial transitions.
