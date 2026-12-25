# Commentary uncertainties

## Round 2 resolutions

The [physical evidence](../analysis/r2notes.md) supersedes the [first round questions](../analysis/round-1/commentary/uncertainties.md).

* [CopyMapColumn](source/game.asm#L9662) at file $2EE1 receives four argument bytes through Invoke or CallInWindow. The latter selects bank 1 via $E1 at $1C121, $205F3 and $20CF0. Keep 30 and 31 fixed. The middle window temporarily holds bank 19. Which visual layers the two bases represent remains unclear. Prompt and text calls establish the palette copy lengths and format boundaries after [FiefScanOrder](source/game.asm#L9784). The twelve-index ordering criterion is unclear.
* [CallMappedBank](source/game.asm#L102438) supports either switchable base for the [bank 21](source/game.asm#L90157) and [bank 22](source/game.asm#L90175) veneers. This does not establish normal invocation. The eight null headers have no stable routine target under the dispatch convention.
* [ReservedDispatch](source/game.asm#L100099) at $3EBA5 stacks the dispatch restart. In the artificial test with banks 2,13,30,31 and RAM 5, opcode $FF instead selected $3EBA6. Its BRK stacked $EB98 inside the JMP, then CLI and CPX ran before another interrupt with break clear. No subsequent BRK/RTS was observed. The byte is the first BRK’s signature. A distinct supported control path would warrant revisiting the alternate entry. No new structural request.

## Continuing dependencies

* Script references give local link contracts. The 594 direct cross-slot operands all match entries with banks 4–7 paired to bank 2, 8/10/11 to 9, and 14 to 15. This assumes those slots at the calls, not across mapper writes. The interpreter and shared native helpers require 30/31 when referenced. No additional CPU views or execution observations were written. One script spans 14 and 15 and even splits an Invoke before its cleanup byte.
* Text hints come from printable data at literal targets. Exact formatting, indirect callback choices, status meanings, most campaign fields, individual pattern use, roster parameters and several array boundaries are uncertain. Labels for shared scratch reflect one use. Earlier reference and pattern checks are in analysis/investigation.md. Mechanically decoded operations and frame-relative offsets are the stable guide when script names only summarize part of a routine.

### Campaign routing and additional bank evidence

[CheckUnification](source/game.asm#L97570), physical $3E013, compares the word at offset 20 in each of 38 records beginning at CPU $604D, stride 25. A mismatch returns immediately. If all match and $600B is zero, the script sets $6037 bit $20. Otherwise it reads the first word through the common owner pointer into $7A8F, sets $6037 bit $10 and calls service 2 with slot 1 and register $EE. With the runtime pair resident this brings in physical bank 14 at $8000. [RouteCampaignScene](source/game.asm#L75792), file $1C51C, saves slot 2 and selects register $EF (physical 15 at $A000). Its $10 test at $1C59F leads to a call at $1C5A2 into [ShowUnification](source/game.asm#L75068), file $1C1B6. Earlier flag tests may take priority. The scene passes $7A8F to CopySmallRecord, then uses the text buffer and the victory text referenced at $1C39F. See the [route record](../analysis/gameplay.md) for the distinction between ordinary play and artificial victory testing.

The new expression notes track straight-line loads, pushes and arithmetic, resetting at control-flow joins. Calls shown inside expressions refer to previously computed results. Opaque control-flow joins retain stack operations without invented argument values. Shared scratch names can reflect one use among several, particularly the battle and menu work area. Script descriptions summarize local effects and inputs, not complete execution contracts.

## Final callback review

[Redirect results](../analysis/redirect/r02-domain/results.md) use pre-edit line numbers. All thirteen indexed arrays now have symbolic entries. The table lengths follow the consumers and adjacent text or controls. They do not establish a bounds check on every path. [Orders](source/game.asm#L61261) use bank 8 for indices 5 and 15, bank 10 otherwise. The bank-9 [same-side predicate](source/game.asm#L55009) negates the existing opposite-side test. The optional word at $78D2 serves as [TextWaitCallback](source/game.asm#L93103). The two named stores clear it. Indirect writes through aliases remain possible.

A further [training pair](source/game.asm#L41884) occupies physical $F653..$F657, exclusive end. The two choices are decremented before indexing in bank 7. The selected procedure addresses $A419 and $A46E take effect in bank 4 through register $E4. The menu starts at the next byte. These are existing interpreter data and entry views. Four skipped fragments at $15216, $15281, $157AC and $1630F resemble surplus script transfers. No alternate script path is established.

The [bank 19 arrays](source/game.asm#L90101) establish paired tile and attribute groups. Their appearance and the permutation’s rationale are uncertain. SideContext, SideBit and SetupChoice share a CPU location. Use the instruction width and current RAM mapping to distinguish the word and byte contexts.
