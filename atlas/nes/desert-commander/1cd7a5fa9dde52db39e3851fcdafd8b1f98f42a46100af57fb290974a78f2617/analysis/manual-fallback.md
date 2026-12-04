# Explicitly authorized residual-byte fallback

The user authorized a batch-only exception for at most ten remaining physical ROM bytes: “Mark the listed remaining bytes as generic Data with unknown meaning using the supported annotation API and Manual provenance.” The instruction expressly states that this is a user-directed fallback, not an observed or statically proven data role. Unknown describes meaning; the region kind must classify the bytes.

The supported analysis store complement was checked before mutation and matched exactly seven bytes in five physical file intervals (header included):

| Offset | Length | Physical PRG bank | Annotation ID |
|---:|---:|---|---:|
|9720|1|PRG01|766|
|84172|1|PRG10|767|
|84229|1|PRG10|768|
|100081|3|PRG12|769|
|104226|1|PRG12|770|

All five supported map.annotate calls used Data and Manual provenance, with unknown meaning and unresolved code-versus-data ambiguity stated explicitly. No semantics, execution views or reachability were inferred. All 765 prior classified regions remain unchanged. The seven bytes are counted separately from the prior 262153 classified bytes: 262160/262160 classified, 100.00%, zero unclassified bytes under this explicit exception. This is not a claim that all 262160 bytes have proven structural roles.

Prior ambiguity included isolated RTS encodings versus separator/storage interpretations and a three-byte LDY-zero/RTS sequence versus a retained return stub. Existing tail transfers, selected predicate arms and return-consuming dispatch did not settle those roles. The [retained rejection review](redirect/round4-20261203-a/rejection-review.md), its primary extracts and residual ledger, and the [coordinator review](coordinator-rejection-review.md) remain historical evidence. The manual fallback does not refute them. The [pre-fallback terminal conclusions](pre-fallback-terminal/final-handoff.md) are preserved.

The [disassembly handoff](user-fallback-disassembly/handoff.md) links the exact before-complement, supported API transcript, region preservation check, validated map and fresh byte-identical pass-006-user-fallback checkpoint. The earlier pass-005 checkpoint contains the unchanged pre-fallback map after an atomically rejected API call; it is preserved historical evidence, not the final checkpoint. The [commentary handoff](user-fallback-commentary/handoff.md) documents full current-source readability, inventory reconciliation, prior-work retention and fresh byte-identical verification. Final editorial acceptance is a separate gate recorded in its handoff and the final conclusions.

No redirect research was resumed for these bytes. ROM backing was unchanged. No toolkit modification, archive execution, deletion, cleanup or publication is authorized or performed by this recovery. Existing toolkit issue NES-001 remains nonblocking; no new toolkit issue was found in the fallback phases.
