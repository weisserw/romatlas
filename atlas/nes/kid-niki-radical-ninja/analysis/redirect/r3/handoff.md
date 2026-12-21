# Round 3 redirect closure · pass-003

Verified [map](../../../maps/pass-003.json) against pass-002 after the [commentary handoff](../../../commentary/progress.md). All 1,834 prior regions match by ID and content. Sorted intervals cover [0,262160) exactly once including the header. Zero unmapped bytes. Evidence supports 262,157 bytes. Only IDs 1835–1837 were added before redirect, each one byte of generic Manual Data at confidence zero by explicit user exception. Redirect proposed and accepted zero additional bytes.

The [R2 rejection review](../r2/handoff.md) and [stage correction](../../investigation.md) still apply. Each physical offset below remains ambiguous between an instruction and isolated data.

* 27679, bank 3, $EC0F. The stacked address resumes at $EC10 and leaves a possible NOP undecided.
* 174871, bank 21, $EB07. Stage index 2 reverses the parity pattern. Tasks 4 and 5 still share $EAB7, leaving a possible second RTS undecided.
* 183950, bank 22, $CE7E. Quartet alignment rules out extending the adjacent frame backward. A separate RTS remains possible.

No new entry contract or data access distinguishes these alternatives. No new reachability claims or experiments. The [ledger](../../leads.json) records checkpoint hashes, five verified leads and zero ready, added or updated leads for this redirect. Final editorial acceptance remains with the coordinator.
