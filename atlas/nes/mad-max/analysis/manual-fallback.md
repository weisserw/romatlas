# Round 2 disassembly handoff — pass-002

The user authorized a batch exception for at most ten residual bytes. The internal state, current map and pass-001 map matched exactly before editing. An independent coverage check found four one-byte gaps, no explicit Unknown regions and no overlaps. Only these gaps received generic Data via map.annotate with Manual provenance, confidence 0, unknown meaning and no label or execution view. Ranges include the header and exclude the end. CPU aliases describe the prior bank context.

|Region ID|Physical file range|PRG bank|CPU alias|
|---|---|---:|---|
|1217|[$05957, $05958)|2|$9947|
|1218|[$09928, $09929)|4|$9918|
|1219|[$19781, $19782)|12|$9771|
|1220|[$1C117, $1C118)|14|$C107|

The [prior redirect review](redirect/r001-contracts/review.md) still applies. Each of the first three bytes lies between a renderer return and the next hook. The fourth follows an unconditional jump and precedes the DMC address pairs. Each could encode a return or be inert. The user-directed designation resolves map coverage only. Code versus data, meaning and reachability remain unresolved. No new research, execution or lead activity occurred.

All 1,216 preexisting records are unchanged. The internal and stock maps validated. [Verification](pass-002-verification.json) confirms a byte-identical [rebuild](../generated/pass-002/game.asm) from [pass-002](../maps/pass-002.json). Next, refresh commentary and editorial checks for this checkpoint, retaining the four explicit caveats. See [progress](progress.md#pass-002) and [toolkit report](toolkit-issues.md).

## Final disposition

Pass-002 supersedes the incomplete pass-001 handoff for batch coverage. Of 262,160 bytes, 7,578 have Observed provenance and 254,578 have Static provenance. The four remaining bytes above carry Manual provenance under the explicit exception. The [editorial review](../commentary/editorial-audit.md), [strict audit](../commentary/audit.json), [byte-identical verification](../commentary/verification.json) and [redirect closure](handoff-redirect-round-002.md) are complete. None of these checks resolves the four bytes’ original roles.
