# R3 · pass-003 bounded closure

[C3](../../c3/handoff.md) reading hash verified. [State](../../state.json) matches [pass-003](../../../maps/pass-003.json) SHA256 28fe05c72b0280560fb0d0936d802bb28e610b7bcfefc6946a4072b356a65dce. Sorted physical intervals cover [0,262160) without gaps or overlaps.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This count includes only three user-authorized [D3 exceptions](../../d3/handoff.md) to structural proof. IDs 2294–2296 are unlabeled Manual Data with confidence zero and no execution views. [Reading copy](../../../commentary/reading-after.asm) lines 16137, 23717 and 35340 preserve the ambiguity. Physical offsets include the header. Effective PRG slots [14,b,10,15].

* R1-film $1605F / $A04F, b=11. The nibble index ends one byte earlier.
* R1-sound $197CB / $B7BB, b=12. Both result paths already return before this byte.
* R1-copy $1ECAF / $EC9F, fixed 15, b unresolved. The restore already returns and the stepped table begins at $ECA0.

The [R2 comparison](../r2-joins/comparison.txt) still shows all four alignment residues and six explicitly targeted simple veneer returns. The [rejection review](../r2-joins/handoff.md) stands. Neither a mandatory exit nor a separator follows from these boundaries. Each $60 remains ambiguous with no established entry. No new premise, research or gameplay replay. [Checklist](../../scenarios.json) unchanged with nine visited and one unavailable. [Leads](../../leads.json) retain six verified and three blocked, none ready. Zero added or updated IDs, zero bytes proposed or accepted in R3. No new toolkit findings. 19 GiB free, scratch 4 KiB. Coordinator editorial audit pending.
