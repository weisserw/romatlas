# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Pass 002 · round 2 handoff

Current-source readability is complete. The [source](source/game.asm), [reading copy](reading-after.asm) and [inventory](review.json) cover all 393,232 bytes, including 35,366 bytes of code, 95,722 bytes of header and other data, and 262,144 bytes of CHR. The [inventory check](../analysis/editor2/report.txt) matched 16,323 instructions to physical offsets and CPU views. All 777 regions and 1,118 review units have summaries and source locations. Some routines span regions and some entry points share tails. The 22 generic blocks without separate units retain their own boundary notes. No pending ranges. Final editorial audit is still pending.

The [previous commentary](../analysis/round-1/commentary/progress.md) is intact. The frozen map and state now match [pass 002](../maps/pass-002.json), SHA-256 6528323d487552ae0bd67a38c1ffa727a78f932c7a7e20c2ba872dc393420e1c. All 761 prior classified regions matched in length, kind, views and evidence. The [carry check](../analysis/editor2/carry.py) compared donor bytes and revised dependencies for the 16 additions. [Inventory reconstruction](../analysis/editor2/inventory.py) recalculated source lines from the edited listing. These scripts describe this revision only.

The [scene fragment](source/game.asm#L6686), [card IRQ dispatcher](source/game.asm#L8322), [contact tail](source/game.asm#L16513) and [release exit](source/game.asm#L21937) now distinguish intact local branches from lost dependencies. The [mask table](source/game.asm#L7315) stores the PPU high byte first. It shares scratch storage with a two-bit command field at another point in the decoder. The [tone table](source/game.asm#L9258) and its sustain and sample counterparts use symbolic high and low planes, including three jump entries that skip saving the phrase return. Revised branch names distinguish movement axes, clipping, palette loops and boundary conditions. The only numbered labels are CHR slice ordinals. Defeated actors [move upward](source/game.asm#L1395) because axis code three subtracts from Y. The [burst heading lookup](source/game.asm#L2857) reaches the preceding jump operand for its first two slots.

[Fresh verification](verification.json) passed byte-for-byte against ROM SHA-256 6c60c79c47797adc26e471a014b0d71fc16382b703a952a486d5c5ca3cf9e199. Source SHA-256 3de474560aa4f21b04532a897e85a5cae4f564208c8a328b551004c101508ba8. The refreshed reading copy contains the complete buildable listing between its standard wrappers. [Remaining uncertainties](uncertainties.md) concern use and interpretation. No structural change, new execution or outstanding redirect question. No toolkit issues found. See the [report](../analysis/toolkit-issues.md).

## Final acceptance · pass 002

[Editorial review](editorial-audit.md) complete after [redirect 2](../analysis/redirect/r02/handoff.md). Updated the sound directory, sample base and uniform suffix notes and their review entries. [Audit](audit.json) passed for 777 regions and 1,118 units. The current [source](source/game.asm) rebuilt byte-for-byte and the [reading copy](reading-after.asm) was refreshed. This supersedes the pending status and pre-audit source digest above.
