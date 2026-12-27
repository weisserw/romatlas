# R1 • structural review, pass-001

[Plan](plan.md) • [prior barrier](../../investigation.md) • [commentary questions](../../../commentary/uncertainties.md) • [map](../../state.json) • [instructions](../../pass1/walk.txt) • [local source](../../../commentary/source/game.asm) • [complement and controls](check.txt) • [pairs, returns and audio descriptors](controls.txt). Reproduce from workspace root with python3 analysis/redirect/r1-contracts/check.py and controls.py. The latter's edges are direct numerical controls only, used for same-window transfers, not cross-bank attribution. The header hypotheses for sound IDs 32–37 cross into FF or A2A2 if read like normal streams, so do not infer their format or use. No new runtime tests or map edits.

## Exact complement and batch

Checked 196624 bytes, 196612 classified, 12 unknown, all between code regions. File ranges inclusive. Each bracket lists effective MMC3 banks from $8000 up, dash unconstrained. D1-residual is the earlier direct-edge and fetch check, not a ruling on structure. This proposal is Static only, no reachable entry claimed. No accepted changes. Independent review requested for 11 bytes.

| Lead | File | CPU | Banks | Previous and next | Proposal |
|---|---|---|---|---|---|
| R1-bypass | 14466–68 | A456 | –,10,14,15 | A455 RTS / A459 LDY | JMP fragment |
| R1-zero | 184C3 | 84B3 | 12,–,14,15 | 84B0 JMP / 84B4 JSR | generic data |
| R1-day | 1C20E | C1FE | –,–,14,15 | C1FB JMP / C1FF LDA | blocked |
| R1-player | 1CE1D–1F | CE0D | –,–,14,15 | CE0A JMP / CE10 LDA | isolated JMP fragment |
| R1-strip | 1D914 | D904 | –,–,14,15 | D901 JMP / D905 LDA | redundant RTS |
| R1-nops | 1EE46–48 | EE36 | 5,–,14,15 | EE33 JMP / EE39 JSR | NOPs |

### R1-bypass • source 16149–16197

The isolated three bytes 4C 97 A4 between the strike RTS and a complete carry predicate exactly duplicate $A48D's jump, including destination. That destination is the unique closing RTS of the immediately following predicate, independently selected by BEQ $A494 and the sole exit after both mismatches. Entering with an ordinary subroutine stack preserves incoming carry and avoids the entire comparison including its bank changes. This distinguishes a bypass stub from a plausible numeric pointer alone. Bank 10 has entry vectors at $A000, no comparable tag-plus-pointer object by $A455 or indexed reader. No assumption the bypass was ever selected. Its evidence is stronger than relying on the register state of the unrelated returning helper.

### R1-zero • source 24141–24210, 24337–24404, 24518–24567, 24782–24797, 25019–25038, 31503–31539

$821F targets $84B4, $84B0 loops to $849F. The decoder commands either return, redirect the stream or drop return frames. Its 51 command vectors at $8643 do not provide a BRK route. $84B3 has no contiguous word reference, and the regular sound descriptors read from $9000 point to channel payloads from $91AA upward. No analogous zero separator rule or convincing alignment unit. In particular $83E0 and $848D zeros before JSR are operands. No need to infer a specific marker.

The only instruction starting at this byte would consume the JSR opcode as BRK's signature. The fixed IRQ vector $DAC6 acknowledges the mapper, restores registers and RTIs without modifying the saved PC. Resumption at $84B5 gives 78 84 E8 (SEI, STY $E8), overwrites the stream high byte, skips ReadEffectEvent and one of four INX instructions before $8502, breaking the X+4 voice selection. Nothing comparable in the walked code uses a BRK trap. This contradicts the local service's register and interrupt contract, beyond lack of an edge. Both neighbors have independent instruction boundaries. Generic non-code zero sufficient, no stream or alignment claim.

### R1-strip • source 31008, 31227–31370

$D6CB JSR establishes an ordinary frame at $D8A9. Compare 88 bytes at $D8A9 and $D981. Only $D8E8 and $D8EC differ, both screen coordinates. Both set the same lengths, fill eight tiles and a trailing tile with $60 and leave no stacked temporaries. The second body ends in $D9D9 RTS. The first has an extra JMP $D8A8, itself an RTS reached by other strip paths, then exactly one $60 before independently entered $D905. Removing the redundant 3-byte transfer conceptually recovers the entire corresponding epilogue. Unlike a stand-alone RTS guess, there is a matching template, valid call/return discipline and endpoint. A blank-tile byte would normally be an immediate operand (see $D8FC), here separated from the last store by a complete transfer with no reader.

### R1-nops • source 34345–34400 and controls in check.txt

Exactly six PRG triples of EA. All five others consist of classified NOPs, including $D88B after a JMP with its own $D750 jump entry, $CB53 at a join, and $EE64, $F9DF and $FA04 precisely after calls to $EFD7. $EE31 bypasses the triple to the palette upload, $EE33 skips the whole component to $EE67. The triple sits at the front of the same component that ends in $EE64's triple. Executing three side-effect-free instructions here would preserve the two prepared pointers and index. A deliberately reserved NOP slot is plausible, but neither a timing effect nor any selection follows. Recurrent exact width and context favor representing the actual NOP sequence even if reserved. No EA bank-fill convention, palette payload or inline reader here.

### R1-player • source 29547–29742 and 29775–29847

Split two claims. Reject a warning-to-depletion control flow edge. $CC39 saves $7B then $7C and JSRs to $CDAC before setting $0100. $CCA5's path via $CDA5 consumes saved high, low, then RTS. Calling it under the warning stack would take the nested return as the pointer and use saved pointer bytes for RTS. The five other interval checks jump to the warning RTS without this extra transfer. No branch reaches $CE0D.

Propose only a disconnected three-byte JMP under the independent contract actually established by $CC4A–56 (active first player, $7B:$7C = $0100, two saved pointer bytes above caller return). $CE08 skips exactly two jump slots and the second contains 4C A5 CC. Its destination is precisely the BNE label at the start of the first player's energy test, in the routine calling the warning, inspecting the same $012B field as the surrounding first-player case. Thus both destination boundary and role are corroborated independently. The immediately preceding player checker contains the same twin-JMP format at $CCED/$CCF0, the second a separate branch stub, and $CEDA/$CEDD and $CEEE/$CEF1 show neighboring examples. No same-bank data structure resembles an inline tag plus isolated player label. This supports an isolated instruction fragment over arbitrary data. The paired controls do have incoming edges, so no claim that this one forms a working switch or that an actual caller supplies the frame. Review this distinction especially closely.

### R1-day • rejection review, source 28064–28269, 36447

$C1FE could be a vestigial RTS between the $C1FB loop back and separately called $C1FF, or a one-byte separator. Compare $F970 BCS $F975 / $F972 JMP $F94C / $F975 RTS and $EBBC BEQ $EBC5 / $EBC2 JMP $EB3C / $EBC5 RTS. All 30 classified contiguous JMP/RTS controls in check.txt have a direct return entry (controls.txt). This rules out using those as examples of independently identifiable *redundant* epilogues, not an unreachable RTS per se. $FD1B initializes SP, $FD50 jumps to $C080. $C17F and $C1C8 consume synthetic frames for $C182 and $C1CB. $C1F8 JSR returns before the back edge. No balanced enclosing procedure frame distinguishes an epilogue, and unlike $D904 no duplicate complete body establishes that position. The other module transfers also synthesize their immediate successors. No data reader or fill pattern discriminates the opposite way. A cloned session tail or supported separate return contract would change this judgment. Forcing a stack or additional calendar iterations cannot do so.

## Other avenues

All 19 indirect JMP sites in the walk are five dispatchers checked in D1-tables and fourteen module calls (controls.txt), with fixed $C000/$E000 slots. Searched PRG for every residual word and return-minus-one including interior offsets. No direct candidate words in the supported views. $84B2 matches outside bank 12 are not sound call sites. Swapped aliases $8457/$8458 and $A4B3 lack a consumer selecting the required switched window. No matching omitted routine, indirect continuation or unmapped payload emerged from labels, comments, anonymous regions or gaps. Review of [milestones](../../scenarios.json) and [routes](../../gameplay.md) shows later cities, bonus, Continue and staff roll already visited, no separate boss identified. No unresolved progression state would distinguish skipped slots. No toolkit issues found.
