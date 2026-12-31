# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Pass-001, round 1. Initial editing batch includes header and fixed PRG slots 30–31.
Source SHA fb2428d7522219bac067877b93cc79591a5f3ff079a920fabd78d2d47c6eef34
verified byte-identical by commentary.py. Labels and stage prose maintained
in notes with SHA-guarded apply_notes.py for consistent operand edits and
source locations. From workspace use python3 commentary/apply_notes.py -1 15
plus each newly completed 16 KiB page, retaining prior arguments. Edit notes
only while the guard is active. inspect_listing.py takes decimal page, hex
start and exclusive end. Remaining file offsets [16,245776) plus cross-bank
names and final reading checks. Inventory pending outside the batch.

Batch two verifies byte-identical, SHA dff75a83a9315bb7d75b527b730a6549926cf2b7d19ae52fadcf6bdbe32f3068. Added audio, dialogue, title transfer, sprite and map resources and patterns. Arguments -1 15 0 7 2 4 5 6 8 9 10 11 12 13. Remaining pages 1, 3, 14 (file [16400,32784), [49168,65552), [229392,245776)) and shared bank references, reading and checks. 20 GB free, no scratch traces.

Page three added and verified, SHA b4fa7f12f543c2ce59b442c958adb9d45bdc5236b81c6f1ff36ffb60ed9ce478. Includes projection, terrain, partner tasks, spawn and proximity logic. Remaining 16 KiB pages 1 and 14. Add 3 to the last arguments. Later check symbols for fixed bank calls into mapped pages, immediate constants and field aliases, review summaries and reading copy. Local notes are the precise source of edits for the script. No toolkit edits.

Page one verified, SHA c7ec05ebdd7f065d79894ef620506d2e98db56f27a0b1b962e9c33107ad859fd. Player, menu and credits included. Remaining page 14 file [229392,245776) followed by shared cleanup and reading. Invoke python3 commentary/apply_notes.py -1 {0..15} when page 14 ready, then verify and read.

Page fourteen initial batch verified, SHA 68f69fa86e04fd2ac51d02dbba32e03c8903d0ac84647cbd667d018a29803dec. Reading refreshed. All pages now in notes. Additional helper comments and seam review underway in notes. Cross-bank alias pass and final checks pending. Run python3 commentary/apply_notes.py -1 {0..15} before verifying those edits. Use check.py after read.

## Round 1 current-source handoff

Pass-001 complete for current-source readability. All 343 scaffold entries checked, including all 18 unresolved seams. 1,748 local unit records give source positions and physical ranges. The 16 KiB page number in each record is a layout grouping, and prg_banks gives the effective 8 KiB view or the representative window for a resource. The header has no CPU view. Preserve the original execution views for reachability or classification. No pending readability ranges. Editorial audit stays pending.

The final [buildable listing](source/game.asm) names direct branches and calls, mapped service entries, RAM, shared scratch interpretations, indirect record fields and constants. It uses word directives for verified inline selectors, clear parameters and interrupt vectors. The larger data blocks keep their original binary backing with explanations of visible format and known consumers. Subsequent work should preserve the listing itself. The local pass-specific edit notes, aliases and SHA guard are historical helpers, not a workflow for a changed map.

Reading checks and repairs included the following paths, with locations in game.asm.

- [Audio dispatch](source/game.asm#L1890) consumes a call-site pointer and jumps to direct addresses. [Music event parsing](source/game.asm#L2199) separates command, duration and pitch before the [ten handler words](source/game.asm#L2341).
- [Credits](source/game.asm#L11636) turn the line offset into a pointer, advance the saved count with carry, skip spaces and emit four-byte sprites. The [line list](source/game.asm#L11706) follows the group sizes.
- [Dialogue commands](source/game.asm#L16396) use comparison carry to select the [biased words](source/game.asm#L16417). [Stage actor dispatch](source/game.asm#L17340) uses the same fixed service with a different selector domain.
- [Actor terrain](source/game.asm#L24381) records recent samples, selects a slope or gravity and feeds [fixed-point motion](source/game.asm#L24466). [Trial motion](source/game.asm#L24576) restores X fraction and world coordinates after reading ahead.
- [Inline dispatch](source/game.asm#L27263) uses stacked target minus one. [Task suspension](source/game.asm#L27306) stores the continuation and [task polling](source/game.asm#L27317) implements the delay, stage-three extension and phase update.
- [Sprite grid](source/game.asm#L33398) shows reflection, hidden cells, capacity and row wrapping alongside the [tagged frame decoder](source/game.asm#L33495). [Spawn scanning](source/game.asm#L35287) links direction and edge clipping to [slot allocation](source/game.asm#L35465) and [field decoding](source/game.asm#L35487).

After early verification, repaired numeric bank aliases, aliases for reused fields, service comments, unmarked seams and long stretches in animation, map expansion and movement. Checked source locations, bounded units, dispatch references and labels, inspected the [refreshed reading copy](reading-after.asm) and rechecked representative algorithms. [Final verification](verification.json) byte-identical, source SHA-256 eba54ce784cd974db17bff3f0d97e44584da00a621904a7d258c7c00418ac44d, ROM SHA-256 329f7ded1cdbbea272acbec63d25d40dd314f96130db9690f78e62c38093b872. No map change. See [remaining interpretations and redirect](uncertainties.md). Disk free 20 GB, commentary 6 MB. No new toolkit issue. The existing controller and discovery budget issues are nonblocking.
