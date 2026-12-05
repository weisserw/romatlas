# Round 1 redirect handoff

Coherent supported batch ready for independent disassembly. Classification remains **99399 / 131088 bytes (75.83%)**, **31689 unknown**. This phase changed research/lead/scenario records only; it did not annotate the map, edit restored source, rebuild the toolkit, archive or publish.

Input checkpoint: `maps/round01-final.json`; `analysis/state.json` and `maps/current.json` remain identical, SHA-256 `da3bf368d70f606c9dea30785994e54ffa312648896390631abb763a22a31cca`. ROM unchanged. Current-source readability was complete before redirect; source `commentary/source/game.asm` remains SHA-256 `760168b0c67193d6e590f2596880943a6750c694143e3d4084477dfa393c5b32`. Final editorial audit remains pending.

## Exact packet

`analysis/redirect/r01-dispatch-contracts/proposals.json` contains a disjoint **31688-byte proposed union**, all currently Unknown:

- **12809 Static Code bytes**, 6016 exact instruction records, CPU addresses and effective physical 8 KiB bank contexts.
- **18560 Data/Text bytes**, with exact unknown subranges in `data-proposals.json` and `extra-data-proposals.json`.
- **319 inline/table Data bytes**, explicit C440/C584 parameters and twelve consumer-backed dispatch prefixes.
- **1 byte not proposed**: physical `[121601,121602)`, fixed CPU `$DAF1`, byte `$60`.

These are proposals, not accepted classification. `overlap_conflicts` is empty. `proposal-counts.json` separates accepted and proposed counts per physical 8 KiB PRG bank; `unknown-ledger.json` verifies the exact unchanged map complement, neighbors and split dispositions for all 125 unknown intervals. `map-validation.json` reports `ok:true`. `input-identities.json` pins ROM, map/state and source identities. The existing commentary verification remains applicable to the unchanged source; this phase did not regenerate/reverify modified assembly.

Read the packet with `contracts.md`, `graph-candidates.json`, `preservation-expanded.json`, `farcall-nesting-review.json`, both data proposal files and both primary dumps. `extra-role-corrections.json` records consumer-based refinements: room class `$06C5`, attribute templates/cache and RLE nametable streams. The corrected final proposal files take precedence over preliminary mechanical names in the raw dump. Runtime replay is unnecessary to review the unchanged saved evidence.

## Investigated connected batch

R01-L07: followed every supported handler/continuation in the area/room/audio/animation dispatch graphs, including all eleven boss initializer, update and removal variants and a further ten-area pickup/reward dispatcher.

- Removal `$F532..F53E` is **six words**, not eight. Mask0..7 alone was an insufficient extent argument. The 60 property bytes at `$FB43..FB7F` encode removal classes0..5; first target `$F53E` independently ends the pointer prefix. The remaining class bodies were inspected through linked-record updates, deactivation, particle conversion and bank4 area removal.
- `$F604..F609` contains **five packed position bytes** before accepted `$F609` interlude code. The loose type `$14..1D` guard does not establish ten entries: actual property routing uses `$14..18`; later types bypass that indexed path.
- Room wall records establish warp selectors0..10. `$9D5E` has108 room/facing pointers (27×4), all three-byte lists terminate within `$9E36..A247`; `wall-domain.json` retains every list. These independent constraints support eleven-word area prefixes at fixed `$E1E5` and bank4 `$8016/$8038/$8053`.
- Room command writers produce0..4 for five words at `$8050`. Interaction records `$A6A6..A778` produce0/2/3; the seven-word `$8C6A` prefix has an independently bounded first target and default RTS entries. No claim that unselected defaults are dead.
- Collectible records `$A3F7..A4F6` produce1..5; `$9864` has six words including reserved null slot0 and first handler `$9870`.
- Audio high/low nibble consumers prove two sixteen-word prefixes at `$9789/$97BA`; all handlers and supported loops inspected. Bank5 animation has sixteen entries in four groups; its normal0..15 precondition is explicit. Bank4 `$93D1` has ten reward words under the caller excluding house mode and area10.
- Fixed area-hit handlers include explicit nonlocal stack cancellation. `$E341` accepts damageFF, a valid projectile slot, active main boss and zero cooldown; it decrements main `$0509`, not both pair counters. Removal starts cooldown100; bank4 `$8E19` writes `$0753+AreaSelector`, which is final flag `$075D` for selector10.

R01-L08: grouped stalled callees and inspected RAM pointer contracts, bank-save/restore helpers, finite dispatches and constant bank selections. Benign loops are checked by a bounded unified CFG, rather than rejected as recursive call cycles. F4D1/F4EF/F50D/C994/D151 explicitly restore the selected bank. Immediately proved `LDA #bank; JSR C566` supplies effective banks `2*bank,2*bank+1`; variable selections remain local barriers. All ten relevant C584 callee closures have no nested C584 or pending review barriers; this is a local contract, not global nesting safety. NMI uses stacked bank state around direct bank4 audio, so it does not overwrite saved byte29. Remaining automated graph frontiers are already resolved dispatch barriers or known mapper writes, not unexplored callees.

## Independent data and residual review

R01-L09 inspected all identified actionable non-code families, first the large audio/modulation/room/graphics containers, then the residual small intervals exposed by the proposal complement. Meaningful roles were recovered where consumers supported them: seven-byte boss descriptors, signed velocity tables, APU periods/workspace pointers, OAM records, room class attribute templates, count/value RLE nametable streams, ASCII credit/password streams, properties and upload descriptors. Generic Data remains the justified fallback for mixed byte patterns where complete schema or glyph meaning is unresolved. Exact bounds, neighboring code and conflicting starts were checked; legal pointers or rebuilding alone were not used as proof.

New R01-L11 packages 128 bytes of unreferenced but independently coherent helpers. Contracts combine known PPU/shadow-register conventions, header-parser/direct-writer composition, established frame-service calls and closed control flow. Fixed `$EB38..EB47` is a complete `BMI/BEQ/BPL` flags-to0/1/2 classifier; recognizing the complete fifteen-byte contract corrects the apparent pointer prefix and three isolated return fragments. Bank5 `$954A`, `$96AD..96F8`, bank6 `$8D60..8D6A`, `$9808..980D`, `$99B0..99BF` have explicit local preconditions and independently bounded data/known-code neighbors. No caller or natural use is asserted.

The only unproposed byte, `$DAF1`, is an isolated RTS after the previous routine already ends at `$DAF0`, before independent `$DAF2`. No encoded caller/pointer or graph branch was found. An unreferenced one-byte stub and literal `$60` remain competing interpretations. This localized disposition is not a terminal exhaustion review and is not a reason to delay independent review of the supported batch.

## Gameplay and experimental outcomes

R01-L10 / R01-S14: room4 north wall record `[48,63,93]` is the sensor-free selector3 window. Artificial room initialization used bank6 `$8009`, SPFB and the original `$CCBF/$C870` return stack; cursor103/144 and command selection were set from the inspected hit rectangle. The first cursor patch was premature during room setup; its failed timing is retained. From the ready room snapshot, ordinary A/Open changed flags63→E3. Ordinary A/Go then stored Area3; after the message wait, WarpMode1 and a playable cave were observed. No Go/progression flags were forced. `analysis/redirect/r01-room-go/attempts.md`, `probe-v4.py`, `continue.py`, `go3.ppm.png`, `go3-snapshot.json` retain the recipe/result. Natural corridor travel to room4 remains unverified.

R01-L06 / R01-S11..S13: a supported frame-loop progression patch075D=1, palette timer75=0 reached the completion interlude. The paired-actor scene was observed through phase79 reaching0. A separately justified79=1 shortcut from the retained200-frame interlude checkpoint reached bank5 credits. `ending-700.ppm.png` and `ending-fast-snapshot.json` retain that milestone.

The final terminal writer used initialized credits, source pointer9C7F and a supported synthetic call chain `$955C` clear → `$975E` normal glyph writer → `$9229` idle. `final-normal-400.ppm.png` visibly shows copyright1988 / FCI-PONY CANYON / The end; `final-normal-snapshot.json` is retained. `terminal-idle-contexts.json` records actual artificial-scenario fetches at9229/922C/922F in banks10/11/14/15. Earlier attempts omitted the clear or misinterpreted0E as delay. Source showed0E is26-column slide distance and decrements across spaces; patch1 can underflow. The successful normal writer made no0E edits. `ending-shortcut-result.md` preserves all failure scopes and corrected methods. Naturally accepted lethal combat remains unobserved and is not claimed by these shortcuts.

All new runtime observations remain distinct from natural reachability and map provenance. `observation-accounting.json` inventories selected successful artificial trace files; map Observed annotations were not changed. Existing ordinary hallway/room, representative warp0/3/6/10, worm/final boss and password evidence remains intact. Other individual warp variants were not replayed: every initializer/handler was structurally inspected, representative mechanics and ending were visited, and no unresolved selector or entry contract currently requires additional variant gameplay.

## Handoff decision and next work

Updated R01-L06/L07/L08/L09/L10 and added R01-L11 in `analysis/leads.json`; all historical outcomes are retained. `analysis/scenarios.json`, `analysis/investigation.md` and `analysis/progress.md` preserve the current phase/results.

No productive experiment is interrupted. Concrete connected and independent avenues have yielded this combined proposal. Natural laser alignment/corridor route need additional gameplay-specific positioning/route evidence; their structural consumers and broad progression milestones are already resolved, so repeating combat/travel has diminished useful prospect for this batch. DAF1 lacks a discriminating structural premise. Remaining source naming/editorial work belongs after accepted annotations, not this research phase.

Independent disassembly should review/accept or reject the exact proposals, annotate Static versus saved Observed evidence correctly, preserve physical contexts and inline barriers, validate/export/checkpoint and rebuild byte-identically. Then complete full current-source commentary and resume redirect. Do not count the proposal union as classified or declare completion. Final editorial audit remains required even if a later review resolves every byte.

No toolkit issues found; `analysis/toolkit-issues.md`. No toolkit edits, downloads, archive/publication or deletion. Research/captures/source/assets remain local. About28GiB free at handoff; no cleanup required.
