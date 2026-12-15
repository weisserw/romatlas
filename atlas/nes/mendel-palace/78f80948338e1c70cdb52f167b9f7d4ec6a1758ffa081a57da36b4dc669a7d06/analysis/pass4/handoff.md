# Pass 004 · batch exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user authorized generic Data with unknown meaning for at most ten residual physical bytes in this batch. The [preflight](apply.log) independently found the same five gaps in state and current map, both identical to pass-003. Each received one unlabeled Manual region at confidence zero, without an execution view. Evidence supports the previous 262,155 bytes. All five new roles remain ambiguous.

|File offset including header|8 KiB PRG bank|Length|Prior uncertainty|
|---|---:|---:|---|
|$0FE4|0|1|Jump after a phase store already exits|
|$54FA|2|1|Wrapper returns without this byte|
|$7D30|3|1|BRK skips this byte and the IRQ path does not read it|
|$143C9|10|1|Same phase store and jump pattern as $0FE4|
|$1614E|11|1|Preceding loop ends at $1614D|

The [coordinator review](../progress.md#coordinator-rejection-review--pass-003) and [redirect comparison](../redirect/r3/handoff.md) leave both a separate RTS and residual material plausible for each $60. No new structural or reachability claim. Revisit on independent evidence of an entry or use. The three [leads](../leads.json) remain verified. Reused [scenario history](../scenarios.json) without replay.

[API calls](apply.py) validated and saved the state, then exported the map. The first post-save comparison in the log missed the automatic next_id increment. [Independent checks](count.py) confirmed that only five new regions and the expected counter increment distinguish pass-004 from pass-003. [Per-bank counts](counts.md) include 71,342 code and 190,818 other bytes. Observed remains 18,075. [Checkpoint](checkpoint.log) and [verification](../pass-004-verification.json) confirm a byte-identical rebuild. State, current export and checkpoint map share SHA-256 4d396b19ba84c9ae9e62d3c526bd79e19bfd8576eab9eebb00abad833ad4a746. [NES-01](../toolkit-issues.md) remains nonblocking. Editorial results from pass-003 apply to that earlier map.
