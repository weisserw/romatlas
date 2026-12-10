# Round 1 redirect handoff (attempt r1-a1)

- Phase: redirect, round 1. Input checkpoint: round1-commentary-001 (maps/current.json identical; 100.00% classified,
  40976/40976, 0 unknown, so the unknown-complement ledger is empty). The map, source, ROM and binary are unchanged. Only research records were written.
- Attempt dir: analysis/redirect/r1-a1/ (attempt.json = questions, methods and results; tools/ = drivers and parsers;
  *_extent.txt, anim_sequences.txt, provenance_upgrades.json, r1l7_stair_compare_run.txt, run_t*.txt).
  Traces/snapshots: traces/redirect-r1-a1/ (6 coverage files, screenshots, snapshots/).
- Verification: all 1010 new ROM opcode addresses fall on existing Code instruction starts
  (tools/checkcov.py: 0 non-start or non-code addresses). No contradiction with any classification.

## Findings
1. RAM contract for progression. DoorFlags $0592[10] bit7 marks a pending door. ObjFlags+7 bit0 marks the player as hit.
   On a continuing life, writing FloorProgress at PlayLife $BE56 sets the restart floor. With these patches, the
   getaway-car level clear, real game over, sent-back, building 10 (cap path $C337), 2P alternation and a traced
   natural boot were all reached (scenarios a1-a6 and m-car/m-gameover/m-later in analysis/scenarios.json).
2. There is no ending. BuildingNum is written only by the game-start clears and `inc` at $C0C1, and the only bound is
   the layout cap 8. The game loops through buildings (m-ending = unavailable).
3. Exact table extents (from consumer grammar or index domain, without gaps):
   - Metasprite block: 189 records tile $87C2-$9368 exactly, followed by OffsetPtrs, offset lists, AttrPtrs and attr lists.
   - Sound block: 41 sequences tile $FB07-$FF69 exactly. SoundSeqPtrTable has 41 words, and entry 40 cannot be selected.
   - $C487 block is fully structured: 16 sub-tables, including 3 rope-intro animation sequences hidden in
     "LinkedCarChoices" and a 48-byte pointer table at the start of "DoorListPtrsC".
   - BuildingTileRows is exactly 101 rows.
   - 66 immediate-referenced animation sequences have exact lengths.
4. R1-L7 is answered. $F0C0 compares the player flags ($80+) with a floor number (<= $1F), so it is never equal while
   the player is active. Runtime check: 59 samples, $F0CC executed 0 times in 25M operations. In practice an enemy on
   the player's floor still gets mode 2 and tests stairs.
5. $D586-$D599 is five unreferenced animation sequences for the bullet sprites $44-$48.
6. Tasks $1A/$2C were already observed; the round-1 claim that they were not was stale.

## Ready leads (for one disassembly + commentary cycle)
- R2-L1 (high): Static->Observed for 57 regions / 1010 opcodes. a6 is natural; a1-a5 are artificial.
  Recipe in leads.json (checkcov + provenance_upgrades.json).
- R2-L2 metasprite split, R2-L3 sound split, R2-L4 $C487 split, R2-L5 building bounds, R2-L6 animation catalog
  (each re-runnable via tools/*_extent.py).
- R2-L7 commentary corrections: $F0C0 behaviour, documents/sent-back/bonus scene, no ending, difficulty wrap.

## Unresolved / deferred (with reasons)
- Table-indexed animation sequences and remaining sub-tables in $E61D/$F1E3/$D187/$9CA1. Missing fact: each needs
  its own index-domain proof, and the immediate-pointer method does not reach them. This is a concrete next redirect
  avenue after R2-L6 labels exist. It does not affect classification.
- FloorScrollY/FloorNametableBit 8-entry tail: index source not found.
- Lamp mechanic (task $18) runtime check: not exercised. It is meaning-only (code already observed), so prospects are low.
- R1-L1 CHR payload: blocked by missing toolkit upload views (TI-004).
- TI-007 (new): NES emulator.step rejects the documented `instruction` unit.

## Rejection review (compact)
- R1-L2 fragments ($85FB, $8618, $8620, $D099, $E2D0, $EBF3, $EF4A, $F029; 2-11 bytes each, Static Code).
  - Decisive evidence: a scan for the words t and t-1 and for lo/hi immediates returned only misaligned operand hits
    (attempt.json I8).
  - What the scan rules out: direct, table and RTS-style references. It does not rule out code.
  - Independent constraints: each fragment is an idiom sibling of an adjacent observed routine (pointer increments,
    a CheckJumpKick variant entry, a crouch entry, clc/rts tails), and none overlaps an instruction.
  - Competing reading: generic data. It has no positive evidence, because none of the bytes look like non-instructions.
  - Decision: keep Static code with "no known caller". No revised test remains short of new reference evidence.
- R1-L4 $A281-$A284.
  - Decisive evidence: no reference, and a code decode starting at $A283 would consume the NullRoutine RTS at $A285,
    which the natural boot trace (a6) shows executing.
  - Competing reading: a remnant word pair ($A3E3, $973E). It is consistent with data.
  - Decision: keep generic data.
- Gameplay: no milestone was abandoned. The ending is unavailable by static evidence, not for lack of trying.

## Recommendation
A new disassembly/commentary cycle is warranted for the ready leads R2-L1..R2-L7. This is not a terminal handoff.
