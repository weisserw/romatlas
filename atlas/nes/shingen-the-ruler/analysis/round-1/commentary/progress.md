# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · complete current-source commentary

The first baseline and current state still match pass-001 (697ccc34f1365e15b73d32ffb268803a8810c2992691d224a281ef214832a923). Initial verified preparation was followed by the first full review across all 526 physical entries. [Inventory](review.json) records 1,381 local unit slices, including continuations at map boundaries, with no pending region or code-unit gaps. All 59,662 code bytes and 202,491 classified data bytes were covered. Four unknown intervals have boundary notes. Final editorial acceptance remains pending.

[Buildable listing](source/game.asm) includes [RAM, hardware, field and constant names](source/symbols.inc). All 27,505 instructions were examined in bank order through a compact operand view and rendered with symbolic branch, call and memory targets. Entry and mechanism notes were authored by routine and shared across matching jump slots. Branch naming used local control flow, destinations and explicit corrections for common exits, duplicate tests and shared targets. All direct branch destinations with multiple incoming transfers were checked for single-condition labels. Examples include PollFieldChoice, the two alternating path queues in SearchGrid, the pointer and page lifetime in CallBanked and the occupancy test in CheckConquest. The [reading copy](reading-after.asm) includes the symbol key.

The prepared baseline and coherent source edits each rebuilt byte-identically. Fresh [final verification](verification.json) after the last naming pass matched input SHA-256 372f1efe7a27b511ea71c178dbed8dea1eb760d3c1c140342999aa297f7f7a5f. The reading copy was refreshed and all unit locations and lengths checked. The local round-one editing aids under analysis/c1* are baseline-specific historical records. Never rerun these on a later source tree. Preserve the maintained assembly and inventory when carrying work. No lead IDs were consumed or issued. [Uncertainties](uncertainties.md) describes mechanical terminology, generic data, and pending redirect questions.
