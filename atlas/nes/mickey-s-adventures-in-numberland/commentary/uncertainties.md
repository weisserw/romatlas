# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 2

The indexed consumers, script words, mapped calls and PPU loops raised in round one now have structural review in [redirect](../analysis/redirect/r1/review.md) and [disassembly](../analysis/d2/verify.py). No new lead. The following offsets include the header and are physical.

* 1E09D may be a spare RTI. Neither the installed vectors nor the register-saving interrupt path establish its use. At 1E5B1 the branches converge on the previous RTS. The matching bytes at 1E850 and 1E859 follow jumps, so repeated separators and unused returns both fit. See [residual review](../analysis/d2/gaps.json). No new entry or data format emerged.
* RunGridChoice at 11D1B is distinct from the bank nine puzzle. Its mode caller remains unclear. WaitAndPlanSplit, RequestStageClear and the two newly named bank-preserving wrappers also lack confirmed callers. Script targets are supported by stream decoding. Artificial visits establish no ordinary gameplay route.
* The word-like fields at 12BA8 have no confirmed consumer. The extra zero at 1AF1B lies outside the parsed pages. The two zero runs before cast and stage initialization have no established owner. As in round one, exact sample and CHR asset boundaries, shared data roles and some game-specific state meanings remain uncertain.

## Round 3

The four physical singletons above now carry generic Data under the user's exception. This adds no evidence for execution, a data format or a consumer. The [round 2 comparison](../analysis/redirect/r2/review.md) still applies. All other limitations carry forward.
