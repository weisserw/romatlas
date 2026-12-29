# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 handoff

All 429 regions and 892 units reviewed. No pending source ranges or unknown bytes. [Prior review](../analysis/round-1/commentary/progress.md) retained after comparing all offsets, lengths, kinds, CPU views and backing bytes. The frozen source gained only three labels already present in maintained assembly. The [carry script](../analysis/r2/commentary.py) targeted pass-002 only. Updated dependencies and separated two terrain gaps, the wave duplicate, modeled sound streams and their suffix. Checked all source references and long stretches between explanations, including unrolled slot searches and the terrain family dispatch. [Verification](verification.json) byte-identical. Reading copy refreshed. Editorial audit pending.

* [Decoding](reading-after.asm#L3620), [row dispatch](reading-after.asm#L5081) and [neighbor probe](reading-after.asm#L5233) connect the bitstream to the [two-stage destruction](reading-after.asm#L4009). See [correction](uncertainties.md) for redirect.
* [Motion dispatch](reading-after.asm#L10529) preserves the fetched byte through the scratch shift. [Timed steps](reading-after.asm#L10746) explain the lifetime of motion state.
* [Wave records](reading-after.asm#L11511) explain overlapping fields. [Token reader](reading-after.asm#L11870) and [stream layout](reading-after.asm#L12237) separate command effects from model limits.

No toolkit issues found. No changes to execution coverage or classification.
