# Round 3 · current-source commentary complete

Preserved the entire [pass-002 tree](../analysis/round-2/commentary/progress.md) before preparing pass-003. The current frozen inputs match the checkpoint and state. All previous map records, views and evidence compare equal. The generated listing adds only the Manual Data note at file 24067. Reconciled that one-byte scaffold entry with #115 and retained the local uncertainty label. The map remains unlabeled there.

Reviewed 114 regions across 65,552 bytes and checked all 310 unit locations against their labels. The total includes 11,957 code and 53,595 non-code bytes, one of the latter by user exception. No deferred ranges or known readability gaps. Retained prior reviews and checked long stretches in the [reading copy](reading-after.asm), including record copying, shared bit masks, landing, HUD, rewards and the following paths.

* [TerrainAddress](source/game.asm#L2935) combines whole tiles at a 32-column stride. The attribute adjustment advances one row modulo $400 before page parity selects a nametable.
* [DrawCredits](source/game.asm#L3596) consumes seven rows through [QueueDisplay](source/game.asm#L983). The source cursor advances continuously, so [CreditRows](source/game.asm#L3756) supplies 186 tiles and BlankTiles supplies the final 17. Updated short inventory descriptions for related data and preset arrays.
* [AudioDispatch](source/game.asm#L5598) uses the low nibble of A to select a word and sets Y for the operand. [ReleaseVoice](source/game.asm#L5668) returns to [NextVoice](source/game.asm#L5459), which jumps past the isolated byte to [AssignChannels](source/game.asm#L5686). Sorting retains original voice indices for register writes.
* [AwardTypeScore](source/game.asm#L8468) explains the conditional opcode read for type $47, the four-column award and the saved Y exception.

[Uncertainties](uncertainties.md) include RTS versus residue at fixed PRG2 CPU $DDF3, unobserved type $47 scoring and original intent for shared scratch. No new lead or map change. [Verification](verification.json) passed byte-identically against input SHA-256 8daa50b1b717e5bee196c28f5f4c91962c5823c0239de3f32a1c92ec63090b5f. The reading copy is refreshed. Final editorial audit pending.

## Final acceptance · pass-003

[Editorial review](editorial-audit.md) and [strict audit](audit.json) passed. The fresh rebuild matched the input byte for byte. The current reading copy and source cover all 114 regions and 310 units. The sole Manual exception remains unresolved as to original role.
