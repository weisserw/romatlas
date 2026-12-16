# Mario's Time Machine — pass-003 decision

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The map covers the full image under the user's batch-only exception. Static evidence supports 32,099 code bytes and 230,054 data bytes. The other seven bytes have **Manual** provenance and unknown meaning. Evidence alone still leaves their code or data role unresolved.

## Scope of authorization

The user explicitly authorized generic Data only if the full remaining complement was at most ten bytes and matched the listed ranges. The saved state, export and pass-002 matched before annotation. Sorting the 138 physical regions and checking from file offset zero through the end of the image yielded precisely these gaps. File offsets include the 16-byte header. Endpoints are inclusive.

|File offset|Decimal start|Length|PRG bank and CPU alias|Reason for uncertainty|
|---|---:|---:|---|---|
|$12CD1|77009|1|9, $ACC1|The last iteration transfers directly to $ACC2. Apparent references occur in speech and across instructions.|
|$16968|92520|1|11, $A958|The prior setup returns at $A957 and the next begins at $A959. The apparent pointer crosses instructions.|
|$16987|92551|1|11, $A977|The motion reset uses a tail transfer. The timer enters at $A978.|
|$1C585–$1C587|116101|3|14, $C575–$C577|The audio wrapper returns at $C574. The next pass starts at $C578. No known entry distinguishes any subset of the run.|
|$1DACF|121551|1|14, $DABF|The rebound path transfers elsewhere and the next routine begins at $DAC0.|

Each byte could encode a return. The [first review](redirect/r1/review.md) and [second review](redirect/r2/review.md) explain why neither independent return stubs nor spacing can be established. The user chose how to represent that ambiguity. Through map.annotate, regions 139–143 received generic Data, confidence 0.0, no label and no execution view. There was no new observation, static inference or ROM edit. C1-returns remains unresolved. No redirect research was reopened.

The [current map](../maps/current.json) and saved state match pass-003 with SHA-256 `3ac4618b798af08cddd17e33c122593a7a1004c072c90ae95ce887cc43cae3ef`. The [checkpoint rebuild](pass-003-verification.json) matched all 262,160 original bytes. The [phase ledger](progress.md) preserves the bank counts and earlier findings.

