# Round 2 commentary

Pass 002 changed both frozen inputs. Preserved [the entire previous phase](../analysis/round-1/commentary/) before preparation. Compared generated assembly boundaries and checked unchanged region kinds, views, lengths and evidence against prior reviews. Carried their prose and adjusted source locations. Reviewed all 619 entries and 929 units in [review.json](review.json). Scope includes 485 code, 117 data and 16 image regions plus one explained unknown. The two generic sparse regions retain boundary notes. No deferred classified ranges. Formal editorial audit pending.

[Source](source/game.asm) now explains seven spare returns, StopActorTail, both BRK continuations and signature bytes, the defensive boundary and the scroll pair. Both video stubs name ReservedVideoBreak. ChooseCarrierAction subtracts five weights and takes the sixth outcome on the remainder. The extra EvaluatePass word lies outside its domain. [Remaining questions](uncertainties.md) include physical 1982F.

Fresh [verification](verification.json) passed byte for byte against the original ROM and [reading copy](reading-after.asm) was refreshed. Free space 24 GiB, scratch 1.2 MiB.
