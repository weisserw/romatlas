# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001 · Disassembly

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

|Physical section|Code|Data including text and image|Unknown|Observed instruction bytes|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|PRG 0|6757|1435|0|3958|
|PRG 1|2262|5930|0|680|
|PRG 2|0|8192|0|0|
|PRG 3|87|8105|0|0|
|CHR 0|0|8192|0|0|
|CHR 1|0|8192|0|0|
|CHR 2|0|8192|0|0|
|CHR 3|0|8192|0|0|
|Total|9106|56446|0|4638|

No incoming leads or prior state. Verified [raw baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) byte-identical, using configured release and unchanged input. Validated internal [state](state.json) and [checkpoint map](../maps/pass-001.json), generated [source](../generated/pass-001/). Map SHA256 cc787e05bd5d99cd7950b770357e7b69d7e69f9d7a19a57d6752115560866c1b. Evidence on all 569 regions, 90 labels. Structural classification complete pending independent review. Full source commentary and editorial review outstanding. No residual gaps. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Scenarios](scenarios.json) links aggregate ROM instruction offsets in r1. Natural 1898 starts / 3803 bytes, combined 2280 / 4638 including 835 artificial-only bytes, static plus observed 4318 starts. No aggregate drops. Zero capacity intentionally discarded detail events (14,676,936 by obs4). Session-local snapshots are reproducible by route. Initial timeout interrupted a wait loop, no lost progress. A later attempted title restore had no saved snapshot due to that timeout, so two-player trial used a fresh start.

**Structural review.** CPU addresses below map to file offsets by subtracting $7FF0. CNROM switches CHR only. Header geometry and $80A4 writes establish four 8 KiB pattern banks. Vector words at file $800A..800F resolve NMI $8006, reset $8048 and IRQ $8047. Static discovery returned 405 candidates with unresolved indirect dispatch including $8044. [Walker](r1/walk.py) combines bounded toolkit decodes ([decode](r1/decode.py), local all.json), aggregate roots and static successors. $872F rearranges stacked returns for task pointer $86CC, NMI pointer $8716 and sprite $84EA. $8505 skips coordinates and terminated caption, $8261 consumes colors through negative marker, $80B3 uses key/address triples through zero. $8706 and $8722 save continuations. $867E dispatches task slots via $86BE. $9235 loads twenty handler and sprite pairs through $9356 and $937E into scheduler and display helpers. All resolve to coherent task routines including position updates, collisions, yields and returns. Counted spawn lists partition $93C0..947B. No overlapping decoded paths, BRKs or unofficial candidates accepted.

Separate static entries with unconfirmed reachability include $8000 scheduler loop, $823B Y/X PPU address writes and RTS, $8577 inline descriptor setup joining $8584, $97A0 decimal conversion using $97CE producing $0766..68, $97DD sprite header and placement for the same digits with yield to RTS, $A538 pulse sweep through eight periods with balanced task release. [Builder](r1/build.py) documents exact annotations and checks. Scripts describe the original empty-store pass only. [Final refinement](r1/refine.py) extends descriptor words through $9B1C, leaving selectors starting $9B1D.

**Data checks.** Three initial screen streams expand to 1024 bytes each. Across 18 unique section pointers the $81AA run grammar consumes each stream exactly to the next boundary with 62 output bytes per count unit. Independent sprite grids partition four remaining spans exactly by three header bytes plus width times height. $E100 derives sample registers and the initial level from five start/end pairs. Uniform FF intervals between objects are generic, without asserting linker intent. $9D1A..36 (file $1D2A..46) contains ascending sequences and clustered IDs between RTS and initialization. No direct consumer or conflicting target found, exact use unclear. No natural execution inferred from these structures. Editorial follow-up should distinguish task continuations from ordinary subroutine calls and explain the indexed data bases, including $9B18/$9B1C offsets.
