# Pass 002 commentary

Preserved the first round in analysis/round-1/commentary before preparing the changed map and state. Both current inputs match their new frozen copies. Reapplied prior notes by mapped instruction identity and data boundaries, revisited overlapping loads, and checked direct transfer symbols against the current bank views. Nine stage-dependent calls and jumps use separate aliases with their selecting paths explained in source.

All 951 physical ranges reviewed, 522 named code entries and 1,258 units including splits at evidence boundaries. New work includes 11,893 code bytes, 16,914 non-code bytes and both single-byte uncertainty notes. The stage tables, projectile fields, reverse slot links, raw screen and split clocks now appear alongside their consumers. No classified readability ranges deferred. See uncertainties.md for remaining limitations.

Fresh verify matched the original ROM byte for byte and read refreshed reading-after.asm. Final editorial audit remains pending. The local editing scripts are specific to this baseline and should not be rerun over subsequent source edits.

## Final editorial review after redirect 002

The unchanged baseline still has 32,298 code bytes, 229,860 other classified bytes and two unresolved bytes. Reviewed dispatch targets, handler boundaries, symbols and split loads against the stage contexts. TravelRight now begins at the action table target after the event exit. This removes one artificial inventory split, giving 1,257 reviewed units in 951 regions. Corrected the travel layouts, signed wave period and PPU column counts. Added action and movement symbols and clarified branch destinations, pose choices and edge tests. The first audit found a duplicate pause loop label. Separated the save loop from the restore routine, then reran the full audit successfully.

Final editorial audit passed with byte-identical verification. The refreshed reading copy contains both explained unknowns at physical 63259 and 124323. No structural or evidence changes. See audit.json for hashes and review.json for the final findings.
