# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 handoff

Completed current-source readability for pass-001-roles in [game.asm](source/game.asm). The [inventory](review.json) covers 163 reviewed regions with 711 reviewed units across the header, fixed PRG banks 0–3 and CHR. All 40,976 bytes had structural roles before this pass, including 19,215 code bytes. No unknown or deferred ranges. Kept the historical structural map and baseline intact. The final editorial audit remains pending for the coordinator.

Named direct and computed control flow, the paired spy and strategy records, shared arguments, hardware, display requests, mode and state values and data substructures. Dispatch words now refer to named handlers. Data notes connect packed records, sequence terminators and index calculations with the consumers. The [reading copy](reading-after.asm) was checked for long paths and nearby explanations. Follow-up edits separated overlapping scratch meanings, clarified masks and compared scripted commands against the stored button runs.

| Source example | Path checked |
|---|---|
| [Storage](source/game.asm#L1552) | Room wrap and six eligibility probes lead to [nibble insertion and a nonlocal return](source/game.asm#L1607). |
| [Video queue](source/game.asm#L3339) | Sixteen address and tile triples, separate attribute patching and synchronous flush connect to [NMI priority](source/game.asm#L3768) and [producer release](source/game.asm#L3987). |
| [Animation](source/game.asm#L4979) | End markers select a chained action or release the saved action and cursors. |
| [Audio](source/game.asm#L7469) | Four directories, bias and control fields initialize pattern cursors and timer state. |
| [Escape](source/game.asm#L10943) | Room, pixels and A gate the door. [Case checks](source/game.asm#L11005) distinguish the per-spy holder from shared inventory and training rules. [Flight](source/game.asm#L11296) advances two fractional accumulators. |
| [Navigation](source/game.asm#L12638) | Direction ranking, descriptor probes and destination triples show where the loop depends on the room layout. |
| [Results](source/game.asm#L14109) | Complement seconds in glyph space and use wrapping decimal loops to recover elapsed minutes. |

See [remaining uncertainties](uncertainties.md). No new structural edits or redirect candidates are required by these observations. No claim of complete natural reachability.

Fresh commentary verify passed byte-identically to SHA-256 7ca704e6f27087185b768240160c64fd56341335d154ce5104b46804330f8e0a. Initial handoff source SHA-256 3a70e4706bcaa08176cbfd6cd52235510d18a799bbecd67b7cc8ab0492955b60. Refreshed the reading copy after verification. State, export and both frozen JSON snapshots match SHA-256 83204c5848c8301048117afa4782f2b321ef9b6f89793941b9aefc247e32142a.

## Round 1 editorial repair after redirect

Applied the [room review](../analysis/redirect/r1-rooms/review.md) at [storage](source/game.asm#L1552), [east boundary](source/game.asm#L6830), [route overread](source/game.asm#L12638), [feature ten](source/game.asm#L12804) and [cursor handling](source/game.asm#L12963). Corrected the [wrapped turn comparison](source/game.asm#L12875) to reflect A equal to zero. Standardized room and direction arguments at the object, contact, rendering and [denial](source/game.asm#L13788) paths. Distinguished planner scratch from the flight accumulator. All prior label lines stayed fixed. Checked all 711 unit references and updated affected summaries and [limitations](uncertainties.md).

[Verification](verification.json) is byte-identical to the same input with source SHA-256 f41430cc731d2a3930b25e9be2e6eb314c3802526a4ddf7e96d8bde1ebd6249f. Refreshed and inspected the [reading copy](reading-after.asm). No deferred ranges or structural changes. Final editorial acceptance remains pending.

## Final acceptance

[Editorial review](editorial-audit.md) and [audit](audit.json) passed on the repaired source. All 163 regions and 711 units reviewed. The refreshed reading copy contains the audited assembly.
