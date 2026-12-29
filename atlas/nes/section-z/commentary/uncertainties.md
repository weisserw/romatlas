# Pass 003 · residual questions

[Pass 003](../analysis/pass3/handoff.md) records the following two bytes as Manual generic Data by explicit user exception. Neither has a proven entry or data role. Both remain separate in source and retain their physical contexts. The prior investigations below still apply.

* P1-RTS.Fire at file $19F09, $9EF9 in physical 12 with [12,13,14,15]. [Selector](source/game.asm#L8930) opens or rejects at the same preceding RTS. [Normal and low-energy traces](../analysis/pass2/fire.txt) show fetches at both $19F08 and $19F0A, leaving [this byte](source/game.asm#L8963) undecided. The [pickup](../analysis/pass2/take.json.gz) confirms type 3 and energy 20 to 16. No new evidence that a return or data record starts at the second $60.
* P1-RTS.Latch at file $1C018, fixed $C008 in 14 with [null,null,14,15]. [Latch boundary](source/game.asm#L11949) sits outside the identity run and before a self-contained checksum setup. The page scan starts at $C100. Even a suspected disabled checker needs evidence connecting this byte to its entry.

The [final boundary review](../analysis/redirect/r2-boundaries/handoff.md) checked the [comparisons and alternative interpretations](../analysis/redirect/r1-contracts/evidence.md#rejection-review-and-residuals), [primary results](../analysis/redirect/r1-contracts/results.txt) and [follow-up](../analysis/redirect/r1-contracts/follow.txt) independently for each. A computed destination or bounded non-code pattern covering either exact byte could discriminate. Repeating the same fire route or executing a forced RTS would not settle either role.

## Interpretation limits

[Pass 002](../analysis/investigation.md#pass-002) resolves the earlier structural questions on the stack fragment, disk timer loads, final glyph row and current empty display. [StackFragment](source/game.asm#L18209) still lacks a reliable return contract. [Timer setup](source/game.asm#L17414) ends before the missing continuation. [EmptyBootStream](source/game.asm#L17425) describes this cartridge only. No functioning disk startup inferred.

The [tracker carry](source/game.asm#L966), [variant timer](source/game.asm#L5260), [scratch-indexed shot test](source/game.asm#L6222) and [fourth interval](source/game.asm#L10665) remain mechanically described. Original intent, exact song and area resource subdivisions and some actor identities remain uncertain.

[Satellite state 1](source/game.asm#L10796) selects the second word at file $1ADEE, targeting $AE55 in bank 13 with [12,13,14,15]. [Inline dispatch](source/game.asm#L17635) doubles 1 and increments Y twice. At [TickSatellite](source/game.asm#L10863), file $1AE65, Y therefore indexes ObjFracX. The handler queues OrbitCue when that byte is at least seven and FrameCounter has a zero low nibble. The overwritten $0D happens to match ObjStep. Whether the author intended to test that field is unknown.

[Checksum simulation](../analysis/redirect/r2-boundaries/check.py#L38) gives $A3D8 against stored $C6B1 for this image. [SumProgramPages](source/game.asm#L11968) feeds carry back into the low byte, including carry set by comparing each new page against zero. Failure is consistent with an unused checker. Neither execution nor a guard at $C008 follows from the mismatch.
