# Handoff: round 3 commentary

Status: **COMPLETE** for all currently classified source (checkpoint round-03-disassembly). ROM
classification is 131,086 / 131,088 bytes. Only bank 3 $8512-$8513 is unknown, and it has an
explanatory note. Whole-ROM classification is a separate requirement and is still 2 bytes short.
The final editorial audit was not run, because it is reserved for archive acceptance.

## Scope
- The map changed from round 2, but only in its annotations (sha 206d783e -> 9d554f63). The
  entire round-2 commentary was preserved at analysis/round-02/commentary/ and checked with
  `diff -r` (identical); analysis/round-01/ was left untouched. `commentary.py prepare` then
  built a fresh byte-identical baseline.
- before/game.asm and the 529-entry scaffold ranges are identical to round 2. notes/ and tools/
  were carried over, and gen.py reproduced the round-2 source/game.asm exactly. All names,
  comments and review credit therefore carried by physical range, and the carried edits were
  reverified.
- Content fixes:
  - L-R3-03: The EnterSubMap, SubMapSpawnIndex, Land RAM and bank-0 header notes now say
    that sub-maps are maps 7 and 8 only. SubMapRequest is only ever set to $81 or $82.
    Map 6, LandGfxBankTable entry 6 and the $DFCE RTS byte are never selected.
  - L-R3-01: Notes on HoppingThief ($ACE2/$ACEA), SetObjSpeedXFromTable, ObjSpeedTable and
    FindSolidObjectX. Entry 1 is read from $F332-$F333, the `lda #$00` bytes. The effective
    speed is $00A9, which overwrites the $01 stored just before. Whether the overlap is
    intentional is unknown.
  - L-R3-02: LatchSlideFromJoypad now records confidence 0.8, the four constraints, and that
    its reachability is unknown (not dead).
  - FinalSequence, ShowEndingScreen, TreasureCollected and DamageBoss now note that the
    ending, land clear and boss rooms were observed only under RAM patches (S04/S05/S08).
    Boss defeat by damage was never observed.
  - commentary/uncertainties.md and progress.md were updated.

## Readability assessment
- All classified source meets the standard:
  - 421 global labels, 1,250 local labels and 291 data labels; there are 0 auto names.
  - Every data region has a role/format note.
  - review.json shows 529/529 entries reviewed and 894 units; editorial_audit is pending.

## Verification
- A fresh `commentary.py verify` passed: ok, byte_identical=true, source sha256 c79f5b19...
  (commentary/verification.json, analysis/round-03-commentary-verification.json).
- `commentary.py read` refreshed reading-after.asm.

## Unresolved meanings
These are listed in commentary/uncertainties.md:
- the identities of object types;
- the game role of maps 7 and 8;
- respawn code $85;
- the purpose of the neighbour half-rows;
- the 8 uncalled routines (reachability unknown);
- whether the ObjSpeedTable overlap is intentional;
- the bank 5 FramePtr entries that point to RAM $04C0, and the bank 4 block $B840;
- $FFEC-$FFF9;
- the boundaries of individual sound streams.

## Remaining gaps
- None in the current classified source.
- Bank 3 $8512-$8513 stays unknown. It can only be reopened with new entry evidence (L-R3-04).

## Toolkit
- No new issues. TK-001 and TK-002 are unchanged.
