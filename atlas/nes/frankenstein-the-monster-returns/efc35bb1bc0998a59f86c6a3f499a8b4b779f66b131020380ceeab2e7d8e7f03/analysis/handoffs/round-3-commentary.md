# Round 3 commentary handoff: COMPLETE (current-source readability)

- Input: checkpoint round3-disasm, 262,160 / 262,160 bytes classified, 0 unknown. Classification,
  maps/ and input/ were not changed.
- Output: commentary/source/ and the reading copy commentary/reading-after.asm.
- Verification: `commentary.py verify` ok, byte_identical true. Copy:
  analysis/round3-commentary-verification.json. `commentary.py read` ok.
- review.json: 2205/2205 regions reviewed, 1,978 units. editorial_audit is pending; the coordinator
  runs it.
- The round 2 commentary is in analysis/round-2/commentary/ (without the two game.o files).

## What was done
- RD2-L01: all 11 corrections and names applied. Looks taken from screenshots are marked as
  descriptions; names printed by the game are marked as such.
- RD3-C01: formats and consumers of the 69 CHR data regions documented (annotations/chr.json).
- Docs re-checked against the code in all eight PRG banks. About 2,235 docs read; 208 correcting
  edits, roughly 9%. The count includes imprecise wording and stale aliases, not only false
  statements. Every edit is in commentary/annotations/round3-changes.json.

## Typical errors found
- Projectile and item types (slots $60+ and $B0+) described as object types of bank 2.
- Inclusive end slot of FindFreeObjSlot given as exclusive.
- Reversed directions and conditions, wrong frame periods, RAM aliases in place of values.
- Examples: ObjType1D_MoveSteer moves on about 15 of 16 frames, not 1 of 16. Obj3Type24 never
  walks. CutS0_Part2_Leave draws until Y $CC, not from it.

## Corrections to earlier handoffs
- round-3-disassembly.md says CutS1_InitPart5 reads ChrScreen_60. It is CutS1_InitPart2 ($1:AC4A).
- The shots of the giant Frankenstein are projectile type $0F, not ObjType $0F.

## Not re-checked
- Data and table docs were not compared with the bytes; inline notes and ram.json/constants.json
  were checked only where they touched a corrected routine.
- The re-check was one reading by one worker, so isolated errors may remain.
- About 80 runs of more than 40 instructions still rely mainly on the doc at their head. Block
  comments were added to about 35 places, mostly in such runs.

## Open
See commentary/uncertainties.md. Candidates for a runtime check: DlgFinish_Scene12 (the bomb also
sets KeyItemFlag) and the appearance of enemy types $09, $0A, $0C, $12, $2B and $2C.
