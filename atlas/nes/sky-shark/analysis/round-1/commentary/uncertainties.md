# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 questions for redirect

Physical file ranges include the header and exclude the upper bound. The two provisional code views below retain the pass-001 classification for this editorial pass. Check incoming flow against the current region views and dispatch words before splitting the tables. Neither claim needs a natural encounter.

* [$58FD..$5901](source/game.asm#L7003), CPU $98ED with PRG [2,3,6,7]. CycleSpread masks phase to 0..3 and reads all four possible delays through the indexed base. LDY #$18 guarantees the BNE to FireFan. The following independent handler TimedSpread is selected by the behavior table. PHP three times would also spoil that handler's return stack. Prefer four data bytes.
* [$DC3F..$DC45](source/game.asm#L10176), CPU $DC2F in fixed PRG [*,*,6,7]. PaintPaused starts X at five and reads exactly six bytes backwards into PPUDATA, spelling PAUSED. ErasePaused clears six cells at the same position. LDA #0 guarantees the branch over the table, and DrawPausedFrame independently jumps to CheckButtonSequence. Prefer six text bytes.
* No caller established for [JumpToBlastTest](source/game.asm#L5260). Its target takes the existing bomb state and starts the square bounds test directly. The reset copies are source views and do not establish post-write bank persistence. The receiver's external $5000 destination remains unresolved.
* Formation and supplementary streams, exact boundaries between music phrases, fine details of terrain control bytes, and the roles of some pattern tiles remain uncertain. See the indexed consumers, dispatch arrays and duplicate-tile checks in [investigation](../analysis/investigation.md). Mechanical names describe observable structure. Stage and enemy identities are not assigned from artificial checkpoints.
