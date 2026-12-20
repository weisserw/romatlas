# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

Names describe the static behavior. Zero page, audio registers in RAM and the collision bitmap have overlapping lifetimes. In particular the menu backup shares the mask buffer. Specific object identities and tile artwork, complete track extents, full layout of high-bank descriptor streams, signed-looking bytes near the jump test and the trailing scene data remain uncertain. Reviewed direct references, indexed bases, pointer arrays, repeated strides and the [existing boundary investigation](../analysis/investigation.md). Binary spans can contain multiple formats.

Redirect can check the following independently in [source](source/game.asm).

* Low PRG files $6E81, $6ED6 and $6FC8 follow reward checks. Compare the count bound, combination digit sign checks and final assigned count against the branch and fallthrough destinations. Check the stack and IRQ return contract for intentional traps. At $32A5 the last music word points at a zero but the command dispatch uses a doubled selector. Check its actual index domain before inferring an entry.
* High PRG $D2FE..D3FB duplicates the start of UpdatePlayerMotion in low PRG. Compare outgoing branches and absolute targets against the room pointer data at $D3FC. The duplicate alone gives no high PRG call contract.
* The stack reset copy extends beyond ResetBridgeImage into the adjacent pad gate. Its switch and jump precede the extra bytes. The independent low RAM copy ends on file $180. Check reads and writes to the last destination for a state byte. A transfer establishes neither execution nor a change to the physical ROM classification.
