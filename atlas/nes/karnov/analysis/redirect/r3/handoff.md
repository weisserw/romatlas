# R3 · pass-003 · closed under the batch exception

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

[C3](../../c3/handoff.md) covers 1,005 regions and 1,214 units with a [byte-identical rebuild](../../../commentary/verification.json). Compared [pass-003](../../../maps/pass-003.json) against [pass-002](../../../maps/pass-002.json). All 1,002 earlier regions match exactly. Sorted intervals cover [0,196624) without gaps or overlaps, consistent with [internal checks](../../d3/results.txt). Of these bytes 37,249 are code and 159,372 are other structurally supported bytes. [D3](../../d3/handoff.md) added only three user-authorized zero-confidence Manual Data bytes.

The [R2 review](../r2/handoff.md#rejection-review) still applies. [Event returns](../r2/results.txt#L43) skip 0x17974 and 0x17B9D in bank 11. The paired calls skip 0x1C4F2 in bank 14. [Current source references](../../../commentary/uncertainties.md) confirm these boundaries. None distinguishes a standalone RTS from residue. An independent entry or bounded data consumer would warrant review. No new structural or reachability evidence, experiments or changes to [progression](../../scenarios.json).

[Leads](../../leads.json) R1-A, R1-S and R1-P remain verified. Zero ready, added or updated. R3 proposed and accepted zero bytes. Final editorial audit pending.
