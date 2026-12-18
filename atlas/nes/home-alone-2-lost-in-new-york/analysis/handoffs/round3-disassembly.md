## Round 3 · pass-003 disassembly · user-authorized exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Before mutation, the loaded internal map matched pass-002 and current.json. Its entire physical complement (header included) was exactly [[44824,1],[99845,1],[121001,1],[129418,1]], four bytes within the ten-byte limit. The user explicitly authorized generic Data of unknown meaning for these four bytes only. map.annotate recorded Manual provenance, confidence 0.0, IDs 1405–1408. The 262,156 evidence-backed bytes remain unchanged. The four exceptions carry no structural or reachability proof.

|Physical half-open range|PRG|CPU alias|Prior ambiguity at each $60|
|---|---|---|---|
|[0x0AF18,0x0AF19)|05|$AF08|The roof actor vector targets the following handler.|
|[0x18605,0x18606)|12|$85F5|The room pointer stores already return at $85F4.|
|[0x1D8A9,0x1D8AA)|14|$D899|The masked index and scene field spacing exclude proposed dispatches.|
|[0x1F98A,0x1F98B)|15|$F97A|Both IRQ paths already return before the separate tile routine.|

A standalone RTS or a spacer remains possible for each byte. See the [prior review](../redirect/r2-boundaries/results.md) for effective slots and constraints. [Leads](../leads.json) R1-return-AF08, R1-return-85F5, R1-return-D899 and R1-return-F97A remain blocked as role hypotheses. R1-roof-trigger, R1-motion-vectors and R1-coverage remain verified. No ready leads, new research or replay. [Scenarios](../scenarios.json) and execution coverage remain unchanged at 6,757 observed starts spanning 14,627 bytes including artificial tests.

map.validate passed before and after edits. Saved state, current export and [pass-003](../../maps/pass-003.json) agree. [Checkpoint verification](../pass-003-verification.json) passed validation and byte-identical rebuild in generated/pass-003. Map SHA-256 8f52c8a7fb18152f1f3d41d6f0a0bb38b1e69bbfec3fa3955bd944889f20181e. ROM SHA-256 96d43e57eefa0703920b35f65ad3293a3e60e7428203ff51a92433c86a94494a. [Toolkit report](../toolkit-issues.md) records no toolkit issues found. Next phase is current-source commentary and verification.

|Physical|Code|Other proven|Manual exception|Classified|Unknown|
|---|---:|---:|---:|---:|---:|
|Header|0|16|0|16|0|
|PRG00|2706|5486|0|8192|0|
|PRG01|3410|4782|0|8192|0|
|PRG02|0|8192|0|8192|0|
|PRG03|0|8192|0|8192|0|
|PRG04|382|7810|0|8192|0|
|PRG05|4538|3653|1|8192|0|
|PRG06|3107|5085|0|8192|0|
|PRG07|2266|5926|0|8192|0|
|PRG08|3361|4831|0|8192|0|
|PRG09|0|8192|0|8192|0|
|PRG10|2890|5302|0|8192|0|
|PRG11|95|8097|0|8192|0|
|PRG12|2857|5334|1|8192|0|
|PRG13|0|8192|0|8192|0|
|PRG14|6304|1887|1|8192|0|
|PRG15|6866|1325|1|8192|0|
|CHR00|0|8192|0|8192|0|
|CHR01|0|8192|0|8192|0|
|CHR02|0|8192|0|8192|0|
|CHR03|0|8192|0|8192|0|
|CHR04|0|8192|0|8192|0|
|CHR05|0|8192|0|8192|0|
|CHR06|0|8192|0|8192|0|
|CHR07|0|8192|0|8192|0|
|CHR08|0|8192|0|8192|0|
|CHR09|0|8192|0|8192|0|
|CHR10|0|8192|0|8192|0|
|CHR11|0|8192|0|8192|0|
|CHR12|0|8192|0|8192|0|
|CHR13|0|8192|0|8192|0|
|CHR14|0|8192|0|8192|0|
|CHR15|0|8192|0|8192|0|
|Total|38782|223374|4|262160|0|
