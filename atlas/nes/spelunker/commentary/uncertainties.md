# Commentary uncertainties

[The byte after TryDebit](source/game.asm#L6111) at file [$2408,$2409), fixed PRG1 CPU $A3F8, is the sole user-authorized Manual Data exception. Its meaning remains unknown. Success and rollback both return one byte earlier. [Redirect review](../analysis/redirect/r1-dispatch/review.md) found no synthetic entry, dispatch target or data layout that distinguishes a spare return from residue. Revisit if an independent control or layout contract emerges.

[Pass-002](../analysis/investigation.md#pass-002) resolved both data consumers. The [platform rows](source/game.asm#L5815) overlap. The [blast table](source/game.asm#L7452) consumes 90 bytes. Its following pair at [$2E30,$2E32) has no demonstrated sentinel read or other known purpose.

The upper horizontal ride, ghost, moving target and power effects retain tentative names based on motion, contacts and inputs. Natural encounter routes remain uncertain. The word after PrepareResults has no established consumer. Sound stream entry points may share tails. The scratch helpers AdvanceSecondary and AdvanceThird have no identified callers.

[Final redirect](../analysis/redirect/r2-helpers/review.md) qualifies the reader search. The sampler can cross file $2408 during its sequential walk. Such a read would also sample neighboring code and cannot identify a distinct data structure.
