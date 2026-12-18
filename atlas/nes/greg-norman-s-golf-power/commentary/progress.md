# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 — pass-002 readability complete

The [entire pass-001 commentary](../analysis/round-2/commentary/progress.md) was preserved before preparing the new baseline. Both frozen hashes match the current map and state, c5406ed33cf2b0a13589a1deabac69bda9ff3789f401e8302757969c2acc5ea3. The two generated listings differ at precisely the eight accepted intervals. The one-time [migration](../analysis/comment2.py) matched unchanged review entries by physical range, kind, CPU views and evidence, adjusted source locations and revised affected dependencies. Do not run it over subsequent edits.

The [review inventory](review.json) covers 881 code regions, 118 other classified regions and 17 unresolved boundaries. All 1,612 unit fragments are reviewed, including 936 distinct code names. All classified ranges have source commentary. The source check found explanations at named code entries and symbolic direct accesses apart from deliberate BIT overlaps. No deferred readability backlog. Final editorial audit remains pending.

The [listing](source/game.asm) explains the two self-loops, wind versus aim branch, grid zero exit, player-one Y accessor, screen-mode return, split row table and six bytes following scroll setup. The screen table now names both destinations. RowBaseHigh and RowBaseLow live at their data definitions. VoiceListPointers replaces AudioTestData in the listing. The [field glossary](source/fields.inc) distinguishes the requested class from the hardware voice that the driver reserves. See [remaining uncertainties](uncertainties.md).

Both annotated builds matched the input. [Final verification](verification.json) reports SHA-256 54295bd0a655393e294956cfcbf477b35af51bdfa92ebbee75fe93b4630be79b. [Reading copy](reading-after.asm) refreshed after final verification. No new toolkit findings. [NES-01](../analysis/toolkit-issues.md) remains nonblocking.

## Round 2 — final editorial acceptance on pass-002

[Audit](audit.json) passed for all 1,016 scaffold entries and 1,612 reviewed unit fragments. The [verified source](verification.json) reproduced input SHA-256 54295bd0a655393e294956cfcbf477b35af51bdfa92ebbee75fe93b4630be79b and the [reading copy](reading-after.asm) was refreshed by audit. Frozen state and map still match the checkpoint.

Checked symbols with digits, direct operands, alternate instruction entries, all unknown neighbors and source references. Replaced generic alternate labels with conditions and effects, including separate horizontal and depth signs, outcode edges and aim underflow. Named the pointer and ink planes. All 21 menu pointers select offsets inside MenuHandlerLists. The file $0DB10 and $1E5BC comments now identify those lists and ScreenMaskPatterns as their immediate predecessors. A branch to the following instruction cannot bypass the page write in RestoreScreenScroll. This and six other zero-displacement branches are noted in place. The [editorial script](../analysis/editor2.py) is historical and should not be reapplied.

No pending editorial entries. [Structural limits](../analysis/redirect/r2-returns/review.md) remain at 20 bytes in 17 gaps. The game-level purpose of some sound commands and menu variants, and the format of the six bytes after scroll setup, remain open.
