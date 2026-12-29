# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

* Redirect should check [TryDebit and SeedHud](source/game.asm#L6081). File [$2408,$2409), CPU $A3F8 in fixed PRG bank 1, resembles a second RTS after the return already used on success and rollback. Inspect synthetic returns and split pointer writers. Compare the finite targets of [DispatchHandler](source/game.asm#L4427) and [FlashReward](source/game.asm#L5938) before hypothesizing another entry. An isolated value alone cannot distinguish code from residue.
* Two pass-001 data explanations can be strengthened. [CheckRaisedRow](source/game.asm#L5444) constructs $A22F plus one parity bit and queues four bytes. Together the two alternatives span file [$223F,$2244). [ScanBlastSites](source/game.asm#L5227) multiplies indices 17 through zero by five, compares two coordinate words and reads a flag index. File [$2DD6,$2E30) holds these records, followed by two FF bytes outside the loop. The map's broad data classes were retained.
* Names for the upper horizontal ride, ghost, moving target and power effects describe likely gameplay roles based on motion, contacts and inputs. Exact names and natural encounter routes remain uncertain. The word after PrepareResults has no established consumer. Sound stream entry points need not delimit exclusive extents. Static-only helpers retain their caller caveats.
