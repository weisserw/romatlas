# Round001 redirect: residual role review

Input: pass-001-reviewed; map SHA256 d54a7104f9c4d0f788b0b69215bc703ec0b32a8e573524a856b67d0c3147bae8.
Current-source commentary gate complete. Static fixed CNROM PRG execution context
[0,1,2,3]; addresses are CPU main, physical offsets include header.
No map/source/ROM/runtime mutation. Proposed bytes 0; accepted bytes 0.

## Changed method and stopping criterion

D007 requested direct examination of alternate-entry/stack contracts, rather than
an inherited claim that missing callers forbid static classification. Previous
D006 accepted a bounded loop using independent internal constraints. Here test
whether local branch endpoints, balanced stack semantics, encoded pointers or
indirect selection provide comparably independent constraints for each tiny stub.
A supported structural contract, even without a caller, would justify a proposal;
legal decoding plus arbitrary synthetic entry would not. Stop each avenue if
only a hypothetical entry and its trivial opcode semantics remain. This is the
first focused redirect review, not a replay of gameplay.

## Primary evidence and exact complement

[Residual evidence](residual-evidence.json) recomputes the complement directly
from maps/current.json and input/game.nes: 65,546 classified, six unknown bytes.
It records bytes, adjacent region boundaries, bank identities, all existing direct
references, candidate indexed bases and exact/address-minus-one word occurrences
in the 32KiB PRG. Reference inventory is
[references.json](../../round-001/references.json); source below is the final
[game.asm](../../../commentary/source/game.asm).
No exporter raw gap was used as proof. All four gaps are between Code regions.

| Physical interval | CPU / physical bank | Exact claim reviewed | Decisive local evidence and disposition |
|---|---|---|---|
| [9472,9473) | A4F0 / 1 | static empty RTS routine or duplicated epilogue | PatchSpecialBuildingTiles at source 5309 saves Y; its odd-step branch and even-step upload converge at A4ED PLA/TAY/RTS ending A4EF. No fallthrough or stack obligation reaches A4F0. Next independent entry A4F1 loads decimal arguments. Retain unknown. |
| [10616,10619) | A968..A96A / 1 | static constant-success tail wrapper JMP A9C3 | CheckStairDamage at source 6009 jumps directly A96B. A9C3 is genuinely LDA #1 / RTS reached by cooldown/no-damage checks; surrounding stairs caller at source 5552 tests returned Z. Thus A968 could implement a useful bypass returning nonzero, but no internal branch, state setup or encoded selector distinguishes that intended wrapper from embedded bytes. Retain unknown. |
| [29459,29460) | F303 / 3 | static redundant RTS after palette tail call | Shared copy path at source 10462 ends JMP WaitNextNmi at F300..F302. WaitNextNmi returns directly to the original JSR caller; its return does not land at F303. RestoreRooftopPalette starts F304 and branches/jumps backward to the copy loop. F303 does not close a pending local stack contract. Retain unknown. |
| [29534,29535) | F34E / 3 | static null player-damage alternate or redundant epilogue | ApplyRooftopDamage source 10536 is JMP F34F, bypassing F34E. Handler returns at its own classified shared exits. Its callers' JSR return addresses remain at the call sites, not F34E. A null-damage entry is plausible but unsupported beyond RTS semantics. Retain unknown. |

These observations falsify *fallthrough/required-epilogue* explanations, not
standalone routine existence. They do not prove dead code or data. Three single
60 bytes lack a repeated noninstruction run; A968's 4CC3A9 is code-like. Generic
data has no discriminating pattern or consumer here. Exact boundaries are known;
role remains materially ambiguous independently for each interval.

## Connected continuation and independent alternatives

1. **Encoded dispatch / alternate entry.** Existing reference inventory has no
direct reference to any residual address. PRG contains no little-endian exact or
address-minus-one words for A4F0/F303/F34E; A968 has six raw word matches, at
physical BCA,1277,18D8,2DF7,2E02,2E0D. Comparing the instruction inventory
[candidates.json](../../round-001/candidates.json), each is PLA (68) followed by
LDA immediate (A9), crossing valid instructions, not an established pointer field.
No inference that split-byte encoding is impossible follows. No concrete split
pointer consumer exists near these routines. The sole established indirect JMP
is audio CE92 through $25/$26 (source 8190..8236). Its command-class/bit gates
bound possible X to even 0..30. All sixteen candidate word values from CEE5..CF03
were checked; none targets a residual (five accepted vectors are CEEF,CEFD,CF03,
CF0F,CF1B; later words are handler encodings). Finding more audio selectors cannot
connect this dispatcher to the six bytes. No arbitrary selector experiment useful.

2. **Stack-generated destinations / shared epilogues.** Reviewed explicit stack
access and PHA/PLA sites in current source, including A2B7 failure status surgery,
CCC2 music decoder-return discard, A3B0 sprite template stores and DE6D OAM rotate.
A2B7 restores the same saved return bytes and changes saved flags; CCC2 discards a
return to unwind, not replace it with a residual target. A3B0's $01FF,X uses X=$70
down to 1, hence writes OAM $0200..026F; DE6D's $01FC,X with X=4..255 writes
$0200..02FB. They are not jump-pointer writes to the hardware stack. Ordinary
balanced PHA/PLA preserves caller returns. No supported return-address synthesis
emerged. This scope is established source paths, not all hypothetical corrupt RAM.

3. **Indexed data extent.** No existing indexed ROM base within a byte index's
reach of A4F0/A968. The only proximity hit for F303/F34E is F276 reading F2C6,Y.
MovePlayerShot source 10330..10390 keeps RoofShotFrame 0..2 by INX/CMP3/reset,
then Y=frame*4 and three iterations read offsets 0..2,4..6,8..10. It cannot require
F303 (offset61) or F34E (offset136) under that contract. Corrupting frame values
would demonstrate an arbitrary out-of-bounds read, not intended data extent.
This negative result is localized to this consumer, not every indirect read.

4. **Independent source opportunities.** Searched current source's uncertainty
markers, generic incbin regions, branch/call labels and the reviewed uncertainty
list. Road service-counter/bonus meaning, special-building visual semantics and
mixed screen/music/graphics schemas are semantic refinements of already classified
bytes. Their consumers and endpoints do not cross a residual; further refinement
has no concrete structural next step for these six bytes. The PCM/graphics/audio
extent methods have already bounded their accepted objects far from the residuals.
No unresolved bank mapping remains: mapper3 switches CHR, fixed PRG context applies.
No missing numeric callee or second indirect dispatcher emerged. Broad gameplay
including ending is documented in scenarios.json; unchanged replay would not test
these static role alternatives. No additional promising actionable avenue identified.

## Compact rejection review for coordinator

Combined constraints are local code adjacency, meaningful shared exits, fixed
mapping, exact instruction boundaries, return-stack behavior and checked
reference/selector domains. They make code stubs credible but do not independently
establish an entry/object role: for the single RTS slices their only internal
contract is 'return'; for A968 the only extra fact is a jump to a known
constant-return exit. This differs from accepted D004 helpers' setup, bounded
arithmetic/loops and shared ABI, and D006's exact four-store loop. Absence of a live
caller is corroborative uncertainty, never the required missing fact.

Strongest competing interpretation: redundant epilogue or disabled routine bytes
left among functions, versus filler/embedded constants in the same positions.
Neither explanation is established. Reject only a proposal based on trivial
opcode semantics plus adjacency; do not reject independent future static evidence.
A concrete new pointer-field contract, shared control-flow path, independently
supported stub layout or observed valid instruction fetch could reopen the
individual affected range. No present source/consumer supplies a discriminating
experiment; arbitrary PC entry would make either byte interpretation execute.
The existing artifacts support no revised classification proposal now. Coordinator
must inspect this reasoning before accepting terminal incompleteness. Final
editorial acceptance remains separate and pending.
