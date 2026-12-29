# Redirect 1 handoff

Pass-001 checkpoint 4371d76e20eed9a7e78d1ff8073f7419fb053f3566d6f4ebff3de75a751b7480 unchanged. [Ledger](ledger.tsv) exactly partitions all 84,682 unknown bytes against the internal map. [Leads](../../leads.json) records five ready proposals, 80,999 bytes in total. None classified during redirect. Inspect together using [notes](notes.md) and [graph](graph) with [artificial observations](observations). The graph includes 18,828 starts and explicitly excludes stack records. The ledger is authoritative for all proposed ranges.

* R1-FLOW 42,266 PRG instruction bytes. Re-decode against the configured binary. Check [extras](extras.py) independently.
* R1-TABLE 8,992 bytes of stack records, directories and associated tables. [Trigger grammar](trigger.py) and [walk](walk.py) give the mechanical contracts.
* R1-STREAM 7,995 bytes for music and patch sections. [Storage test](formats.txt) separates packing from overrun counterexamples.
* R1-DATA 20,283 other PRG non-code candidates, with reference sites and pattern evidence.
* R1-CHRDATA 1,463 bytes of CHR data split away from direct upload code. [Upload walk](uploads.txt) uses RAM-relative origin.

Blocked R1-UPLOAD 3,660 bytes for existing NES-001 and R1-TAIL 23 bytes including isolated returns and a BIT overlap. These are projected residuals if all proposals validate. Any independent rejection requires narrower review. [Scenarios](../../scenarios.json) now include a triggered boss encounter and congratulatory dialogue. No assertion of normal completion. No change to map, ROM, toolkit or source. Scratch 420 KiB, free disk 21 GiB at handoff.
