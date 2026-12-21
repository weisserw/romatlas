# Round two questions

The five single-byte gaps remain outside the map. Each is $60 after an unconditional jump. Direct dispatch and the first immediate-reference search found no entry. Compare the [split envelope callback](source/game.asm#L29903) and [lift callbacks](source/game.asm#L27604) with the preceding data flow for each gap. Check a bounded backward slice at indirect transfers for split loads, computed destinations or paired writes through indexed pointers. Require the active slot context for any match. Neither a forced RTS nor absence from ordinary play distinguishes a spacer from a callable return.

| Physical | CPU | Effective 8 KiB banks for the candidate |
|---|---|---|
| [$5EE8](source/game.asm#L6195) | $9ED8 | 2,3,14,15 |
| [$790C](source/game.asm#L7928) | $B8FC | 2,3,14,15 |
| [$13027](source/game.asm#L18065) | $B017 | 8,9,14,15 |
| [$13B80](source/game.asm#L19563) | $BB70 | 8,9,14,15 |
| [$17A81](source/game.asm#L28776) | $BA71 | 10,11,14,15 |

Previous device, event and actor questions now have [static contracts](../analysis/redirect/r1/handoff.md). List widths describe the stored words. Actual selector reach, specific character identities, many animation and audio values, compressed formats and overlay contents remain partly uncertain. Mode-specific aliases share scratch storage. RAM and cartridge RAM entry symbols express CPU addresses only. See [NES-01](../analysis/toolkit-issues.md).

[Round two redirect results](../analysis/redirect/r2/handoff.md) supersede the proposed callback check. The indirect transfers, immediate pairs and matching return-site comparisons yielded no alternate entry or independent spacer convention for any gap. Reopen on new evidence of a transfer in the corresponding bank context or a repeated layout that establishes a role.

The [round two investigation](../analysis/redirect/r2/handoff.md) completed the callback and consumer checks above. Its positive control recovered the envelope handler but none of the five candidate addresses. Their roles remain unresolved after coordinator review.
