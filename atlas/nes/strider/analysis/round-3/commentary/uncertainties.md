# Pass-003 interpretation limits

Three gaps totaling four $60 bytes remain. File ranges are half-open hex including the header. The [boundary comparison](../analysis/redirect/r2-edge/review.md) finds called empty returns on either side of data, along with direct transitions where no separator occurs. The [pass-003 check](../analysis/p3/notes.md) found no matching entry convention at these sites. For redirect, reopen if an independent caller, record size or copy extent distinguishes the alternatives. A forced return would need a prepared stack and would not establish use.

* [6130,6131) on [2,3,30,31] lies after [the trigger lists](source/game.asm#L7723). Stages 0 through 10 reach FF earlier. An additional pair here would take the opcode of SelectAuxFrame as its second byte. A spare return and residual data both fit.
* [6167,6169) on the same page follows [four frame groups](source/game.asm#L7773). Direct selector stores supply zero through three or $80, whose high bit shifts out. A fifth group would overlap a call. The value $60 can itself be a frame ID elsewhere. Neither two further frame IDs nor separate return entries have a known consumer here.
* [1C76C,1C76D) on [14,15,30,31] follows [the title writer](source/game.asm#L17228). Its duplicate on the player page needs no additional return. DrawTitle selects the following header directly. A separate return or a separator remains possible. The apparent branch from $8756 uses page zero.

S4 [4020,4022) is now Data. The slot width constrains both positions independently of their values. Reopen only on conflicting access or an independent interior contract. No fill method inferred.

[Charge](source/game.asm#L18437) and [shot](source/game.asm#L18781) selectors can reach adjacent handler bytes. [Downward delay](source/game.asm#L21685) indexes by Y despite masking a random sample. The four visible words alone do not bound Y. Sprite identities, spawn conditions, individual graphics and sound extents, and script and trailer purposes remain partly generic. See [earlier interpretation notes](../analysis/round-1/commentary/uncertainties.md).
