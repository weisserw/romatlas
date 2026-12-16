# Round 2 commentary handoff: COMPLETE (current-source readability)

- Input: checkpoint round2-disasm, 262,160 / 262,160 bytes classified, 0 unknown. Classification,
  maps/, input/ and commentary/before were not changed in this phase.
- Output: commentary/source/ (game.asm, ram.inc, constants.inc, hardware.inc) and the reading copy
  commentary/reading-after.asm.
- Verification: `commentary.py verify` ok, byte_identical true. Copy:
  analysis/round2-commentary-verification.json. `commentary.py read` ok.
- editorial_audit is pending; the coordinator runs it.

## Scope and counts
All PRG source. CHR stays binary. 4,633 code labels, 476 data labels, 2,197 docs, 321 inline
notes, 287 RAM symbols. review.json: 2138/2138 regions, 1,940 units, 4,078 source references,
all checked to point at the named label. 127 short regions (mostly RTS tails) still have a
"Part of <routine>" summary; each names the routine it belongs to.

## What changed
- 694 B of new code and 8,939 B of new data named and documented. unknown.json is empty.
- RD1-L08: player state $0C explained and renamed PlayerStateC_PickUp; stale-copy ranges named
  StaleCopy_*; DemoRecordInput and the script format; ObjType05_Fly_TryAttack documented as
  reachable; fixed-bank calls into $8xxx show their target (R1-L08).
- No raw operands, loc_, sub_, dat_ or tab_ labels remain.
- commentary/tools/build.py and review.py were extended (sub-labels in data, pointer immediates,
  button comments, jump-table summaries).

## Corrections of round 1
- SpawnRoomObjects: objects appear in the outer 16 pixels of the screen, not in the middle.
- Player state 6 is the door walk (entered with Up), not a "Down action".
- Left/right were swapped in PlayerSwimHorizontal and in ten other labels; $FF = right.
- Weapon 4: the sign rule for the return flight; talking-head eye and mouth tables;
  DlgFinish_Scene04; a wrong bank reference in ObjType11_Hit.

## Checks of the text
Besides reading the code for every new doc, 44 randomly chosen routines (a few with docs new in this round) were compared with
their docs: one was incomplete and is fixed, none was wrong. The errors above were found while
reading, so isolated wrong statements may remain in routines that were not compared again.

## Unresolved meanings
See commentary/uncertainties.md: object identities, room-to-place mapping, NmiMode 1-4/16 and
the main mode 9 screens at runtime, CutS1_InitPart5, end of DemoInputScript.

## Gaps
None in scope. Weakest spots: about 80 runs of more than 40 instructions are explained
only by the doc at the head of the routine; enemy routines describe mechanics, not identity.

## Questions for redirect
1. Runtime check that CutS1_P4_Done leads to CutS1_InitPart5.
2. Runtime check of NmiMode 1-4/16 and PostDlgMode9Arg 0/1/2, and of object identities (R1-L11).
3. RD1-L08 and R1-L08 can be closed from the commentary side; leads.json was not edited here.
   R1-L12: the table and level-data notes are in the source docs.
