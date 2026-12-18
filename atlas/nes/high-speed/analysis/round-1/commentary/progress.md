# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Round 1 work in progress. Physical inventory parsed. Fixed bank routines reviewed in notes.txt, including stack transfer, DAC playback, mask sweeps and payout. Assembly integration and verification pending. All switchable pairs, data, operands and local branch targets remain in progress.

Reviewed main table, object and presentation pairs through PRG 5. Pair 12 RAM template question C1-RAM saved. Pair 6 onward, shared symbols, data and integration remain pending.

All physical banks now have mechanism notes, with named tables and shared RAM fields in tables.txt and fields.txt. Assembly integration, review records and verification still pending.

## Round 1 commentary handoff

Input verified pass-001. Baseline and state remain byte-for-byte equal to the current map and analysis state. Completed the current-source readability pass across 45,456 bytes of code and 142,805 bytes of other classified material. The remaining 8,363 bytes in 45 gaps carry local uncertainty notes. The original 1,179-entry scaffold now has 1,825 reviewed unit slices across 1,341 names. No classified interval deferred. Final editorial audit remains pending.

[Buildable source](source/game.asm) and [reading copy](reading-after.asm) include banked service entries, frame, contact, object and sound handler words, control destinations, symbolic RAM overlays, hardware, limits and lookup operands. Documented stack replacement in DispatchFrame, the DAC midpoint and delay loops, signed component motion and mask testing, turn payout, mask generation in RAM and alternate glyph entries. Checked multiply targeted branches for shared actions such as DrawBonusObjects_NextEntry. Unknown selectors, effects and profile details remain mechanical. See [limitations and redirect questions](uncertainties.md).

[Fresh verification](verification.json) byte-identical after the final edits. Refreshed the reading copy. No changes to classification, frozen artifacts or input. The working notes and analysis/comment1.py and analysis/edit1.py describe this round only. Do not rerun the editor on later baselines or over maintained assembly. Reuse reviewed physical slices and dependencies where valid.
