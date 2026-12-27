# Round 3 uncertainties

## ROM boundaries

* INTRO1 is now Static Data at file $07811, CPU $B801 in [2,3,14,15]. The [intro return](source/game.asm#L487) precedes zero like the other three local returns. The zero also fits the constant position in five rendering mask setups. [Reset](source/game.asm#L6996) already leaves A clear through the selector. A BRK would skip the adjacent store opcode and leave an extra interrupt frame at the wait loop. [Pass 002 checks](../analysis/pass2/handoff.md) support generic data while leaving spacer versus former operand open. There is no established loader entry.
* RET1a at file $1C250 and RET1b at $1C30A are Manual generic Data under the [two-byte exception](../analysis/pass3/handoff.md) in bank 14, CPU $C240 and $C2FA with the high pair fixed. [Both pointer choices](source/game.asm#L1820) exit before the first. [Both pan directions](source/game.asm#L1918) exit before the second, and fractional holds already branch to their own return. Unlike six other second returns, neither has a distinct incoming branch. The next calls target $C241 and $C2FB. [Earlier tests](../analysis/redirect/r1-static/handoff.md#ret1-rejection-review) cover table indices and indirect paths. The accounting decision leaves a spare RTS and spacing unresolved in the absence of a distinguishing reference.

## Meaning still uncertain

* The pre-intro zeros and isolated pair, some trailing course tuples, the extra title-bank groups, and the trailer have no established detailed use. The corresponding regions retain local boundary notes. The two menu option bytes are equal here, so the purpose of the alternate B plus Start route remains unclear.
* The title writes the address normally associated with disk control. Its effect on this cartridge is unclear. Some music commands advance without an apparent operation. Script, sound and sprite formats describe the consumers in this build.
* [RunRaster](source/game.asm#L6101) and [BuildRasterRows](source/game.asm#L6292) describe the unmodified template at the copied addresses. The delay paths and operand updates follow from code and the pass 001 RAM comparison. No precise scanline or hardware timing claim is intended.
