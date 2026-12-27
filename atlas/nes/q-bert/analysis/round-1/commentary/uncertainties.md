# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

PRG slots [0,1,2,3] are fixed. See source/game.asm and the physical inventory in review.json. Four intervals remain unknown. Redirect should test the two jumps first.

* File $1EFE–1F00, BeforePlay. Compare AdvanceRound's first reads and stores with the ordinary branch in CountRoundBonus. The preceding StartClearSequence path does not establish entry.
* File $5051–5053, BeforeTriangle. Compare TriggerSound's register needs with ScheduleNote and BeginTone. Inspect the nearby bypass and the eventual SaveStream return. A full tail-call contract could matter without natural execution.
* File $01DE and $21CF, AfterAppend and PauseGap. Test for shared return dependencies or table edges independently of a legal RTS decode. No current path needs the extra bytes.

The final zero run in DemoInputs has no established playback bound. The simulator checks for FF but that check alone does not locate the end. SymmetricPairs resembles the board neighbor offsets without a known direct read. Exact sound phrase ownership, certain reused scratch fields and trailer fields remain unclear. No semantic guesses are needed to recover the original bytes.
