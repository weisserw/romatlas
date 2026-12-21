# Round 2 commentary complete for pass-002

Both frozen inputs changed. [Archived Round 1](../analysis/round-2/commentary/) precedes the new verified baseline. The map and state each match their new frozen copy. Physical offsets and decoded boundaries anchor carried notes, labels and local operands. Existing branches into the added code now refer to their destinations. Shared entries AdjustFrameFacing and InvokeStoredPointer replace narrower branch labels.

Reviewed the entire [inventory](review.json) of 2,388 code regions, 779 data regions and 766 unknown intervals. All 3,936 unit records have source locations. No classified ranges deferred. Source covers 44,059 code and 539,846 data bytes including the header. The 202,543 unknown bytes remain unclassified. Editorial audit stays pending.

The [source](source/game.asm) follows credit playback, camera and object motion, contact and action decisions, script handlers, room and exit data, music and sprite composition. Command descriptions give storage order, not a route. Numeric CPU views outside known mappings describe call sites only. See [questions for redirect](uncertainties.md) for callbacks, the natural ending trigger and data limits.

The [fresh verification](verification-round2.json) produced a byte-identical ROM with SHA256 b0d74f4270ad5855f10224c460956f6dfe41d6673a38262ad0d37aa9ce103dd5. The reading copy was refreshed. No new toolkit issues. The archived drafting files and the current drafting helpers target specific frozen inputs. Do not replay them over later edits.
