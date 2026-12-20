# Round 1 commentary — pass-001b

Current-source readability reviewed for the header and eight windows. [Progress](../commentary/progress.md), [inventory](../commentary/review.json), [reading copy](../commentary/reading-after.asm), [verification](../commentary/verification.json). The revised source rebuilt byte-identically. All 1,225 scaffold regions reviewed. The 1,533 code/data records group branch continuations into corresponding units. The 34 alternate entries retain the original encoding. No deferred classified ranges. Final editorial audit pending.

The first review inferred some conditions incorrectly. The revised source uses destination behavior instead. See DrawFlagIcon at game.asm line 9794 for the Y flag and tile pairs, AdvanceOutsideZone at 30945 for all six failed bounds tests and PlayNmi at 8268 for the rotating HUD work. Other examples include BuildTileWriter at 9670, ScanSavedAreaRecords at 19412, DecodeLetters at 22612, StepLine at 24397 and DispatchObject at 26488. Review used control-flow assisted editing and targeted source analysis. Names describe mechanics where story or gameplay intent remains unclear. Reused fields and composite records are context-dependent.

[Uncertainties and redirect checks](../commentary/uncertainties.md) cover the palette run, isolated exits and mapper continuations. No lead IDs consumed or created. No new toolkit findings. [NES-1](toolkit-issues.md) remains nonblocking.

ROM classification: 99.99% (262129 / 262160 bytes classified; 31 bytes unknown).
