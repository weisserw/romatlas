# Round 1 commentary to redirect

Pass 001 current-source review complete. All 457 scaffold entries reviewed. [Rebuild](verification.json) byte-identical. [Reading copy](reading-after.asm) refreshed. No deferred source ranges. Editorial audit pending.

Three unknown bytes remain. [Investigation notes](uncertainties.md) and [pass 001](../analysis/investigation.md) give evidence and checks.

* INTRO1 at file $07811, bank 3, CPU $B801 in [2,3,14,15]. [Stub and loader](source/game.asm#L487). The selector already leaves A zero. The IRQ loop offers no clear BRK return contract. Test independent data or prelude evidence.
* RET1 at file $1C250 and $1C30A, bank 14, CPU $C240 and $C2FA. Fixed high pair 14 and 15, lower pair 12 and 13 during ordinary projection. [Pointers](source/game.asm#L1799) and [pan](source/game.asm#L1906) return before their gaps. Check each spare byte separately against nearby guarded-return conventions or computed entry evidence.

The [RAM program](source/game.asm#L6101) is assembled at $0600 and $0700 only to show the uploaded form. Its origin is the reset copy from file $1F910–1FB0F. No ROM execution credit or new structural claims. Remaining asset and option meanings are listed in uncertainties.md. Preserve this source and review when carrying work to another baseline.
