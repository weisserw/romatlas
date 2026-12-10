# Round 3 disassembly handoff

Status: complete for this pass. Whole-ROM structural classification complete (0 unknown bytes). Next: commentary
(5 new labels + L-013 corrections); editorial/readability gates are separate.

## Checkpoint / verification
- pass-003: maps/pass-003.json (== maps/current.json == analysis/state.json), generated/pass-003,
  analysis/pass-003-verification.json: validate ok, generate ok, verify ok, byte_identical true (map sha256 683479f5...).
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- Per-bank table: analysis/progress.md "Round 3 disassembly".

## Applied
L-012 (r002-a R2-P1) after independent assessment (analysis/round-003/assessment.md; script analysis/round-003/apply.py):
| phys | CPU / context | label | confidence |
|---|---|---|---|
| 0x0C555 | b3 $8545 [6,7,14,15] | StairsStepAnim_ExtraRts | 0.75 |
| 0x0DF1A | b3 $9F0A [6,7,14,15] | AnimateDoorRight_ExtraRts | 0.75 |
| 0x194DA | b6 $94CA [12,13,14,15] | SceneSlideshow_ExtraRts | 0.75 |
| 0x1D1CA | b7 $D1BA [14,15,14,15] | UploadPalette_ExtraRts | 0.75 |
| 0x18010 | b6 $8000 [12,13,14,15] | Bank6Start_Rts | 0.6 (weaker, separate decision) |
All Static Code, 1 byte (RTS), reachability NOT claimed, not observed in any trace.

## Reasoning summary (rejection review)
- Round-2 rejection: decisive evidence = no direct reference (rules out reachability claims only) + "0 calibrating
  instances" (circular: searched only inside Code). Not a counterexample to the code reading.
- Combined constraints: no reader/caller (rechecked: $8000 hits are WRAM pointers $6980/$6E80, flag constants, BIT-skip
  idioms, music data; bank-5 LDA $8000,X reads bank 5 itself); $60 not filler ($FF/$00/$FE); no bank-id scheme across bank
  starts; barrier->$60 idiom 32x, 28 referenced shared returns, none classified as data; 21/22 small embedded data blocks
  have a consumer.
- 0x18010: accepted on code-bank-start regularity (banks 2,3,4,7 begin with an instruction; $8001 is the first far entry).
  Revisit if any reader of bank-6 $8000 appears.

## Not changed
- Provenance: r002-a artificial-scenario fetches not promoted to Observed (see assessment.md).
- Gameplay: no new runs; ending and $F0/$F2/$F6 reached in r002-a. $F1/$F3/$F4/$F5 deferred (WRAM flags, TK-004;
  no classification depends on them).

## Leads
Consumed/verified: L-012. Pending (commentary-only): L-013. Produced: none. Toolkit: no new toolkit issues found
(TK-001..TK-004 in analysis/toolkit-issues.md).

## Commentary to-do
Comment the 5 new RTS labels (unreferenced, reachability not claimed; 0x18010 weaker); replace the round-2 UNKNOWN notes;
apply L-013 (SceneSlideshow = ending/credits, EndingSequence = opening scroll, script-id table, tower layout, boss notes).
