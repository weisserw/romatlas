# Mendel Palace · pass 004 final review

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user authorized a batch-only fallback for at most ten physical bytes. The exact complement of pass 003 consisted of five one-byte intervals, each containing $60. [Pass 004](../analysis/pass4/handoff.md) records them as generic Data with Manual provenance and zero confidence. Their meaning and code-versus-data role remain unknown. The other 262,155 bytes retain their original evidence, comprising 244,080 Static and 18,075 Observed bytes.

|File offset including header|PRG bank and CPU alias|Why the role remains open|
|---|---|---|
|$00FE4 (4068)|0 at $AFD4|The preceding jump bypasses the byte. A similar helper has a different predecessor.|
|$054FA (21754)|2 at $B4EA|The wrapper exits by a tail jump. SceneNullHandler at the same CPU address belongs to PRG 4.|
|$07D30 (32048)|3 at $BD20|BRK skips this byte. The interrupt handler reads no signature.|
|$143C9 (82889)|10 at $A3B9|The phase update jumps away and the next handler can branch back past the byte.|
|$1614E (90446)|11 at $A13E|The fourth row already reaches a return. No separate entry identifies a second exit.|

A callable RTS and residual material remain plausible at each location. The [earlier comparison](../analysis/redirect/r3/handoff.md) still applies. No execution or intended role follows from the exception.

The final review checked every source boundary and unit label against its physical range. Only the five records above changed from the previously audited inventory. I checked the preceding exits and following entries, clarified the phase jump and PRG 4 alias in source and review summaries, and retained the prior names and review credit elsewhere. No emitting statement changed. The [strict audit](audit.json) accepted 1,335 regions and 3,207 units. [Fresh verification](verification.json) rebuilt all 262,160 bytes identically and refreshed the reading copy. No review work remains. [Semantic limits](uncertainties.md) still apply.
