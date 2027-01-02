# Round 2 commentary handoff

Pass-002 current-source review complete. The frozen C1 map and state both differed from current, and the entire [prior commentary](../analysis/round-1/commentary/progress.md) was preserved before preparation. Only [1E91,1E95) and [5659,565C) changed in the new baseline. Compared physical boundaries, views, evidence, generated source and the previous edits. Reapplied C1 naming and notes to the fresh baseline by physical offset with revised dependencies on both sides of the changes. The local helper tables depend on this baseline and source digest.

All 957 regions and 1,378 units reviewed. Checked every recorded location against the physical assembly cursor, including word tables, binary slices and aliases. All C1 unit starts retained. Three additional splits mark the second patch row, border display restore and icon Y placement. Covered 788 code regions (42,760 bytes), 148 data and 16 image regions. No classified backlog. Five isolated bytes remain unknown with in-source boundary notes. See [uncertainties](uncertainties.md) for the unresolved entry and interpretations. No new structural lead. Final editorial audit pending.

Checked the [reading copy](reading-after.asm) for long unexplained paths and data formats, including these routes.

- Lines 5892–6155 and 15651–15884 trace button priority, pose and scroll selectors, signed windows, held offsets and 8.8 velocity. See [game.asm](source/game.asm) lines 5058 and 5202. Lines 7563 and 8293 connect permission indexing to the fixed data layout. Lines 16466–16502 show the grip pair index.
- Lines 13756–13819 show the versus gate, eight forward writes, one-based reverse index and scroll restoration. Source lines 12877 and 12906 connect the adjusted base to ReverseHudTileIds.
- Lines 19213–19262 and 19358–19390 show stack-based option wrapping and packed icon coordinates. Lines 23131–23161 show held-pose rectangle lookup. Lines 30385–30480 follow stream commands, note lengths and octave shifts.

Fresh [verification](verification.json) passed byte-identical with SHA-256 19381b0f5b368082d47cedddc10ba91987d2ce76a55b45112e899247d7213034. Reading copy refreshed after the last edit. Whole-ROM classification remains incomplete.

## Final acceptance

[Editorial review](editorial-audit.md) and [audit](audit.json) passed on pass-002, 957 entries and 1,378 units. Refreshed reading and byte-identical verification. Five unknown bytes remain.
