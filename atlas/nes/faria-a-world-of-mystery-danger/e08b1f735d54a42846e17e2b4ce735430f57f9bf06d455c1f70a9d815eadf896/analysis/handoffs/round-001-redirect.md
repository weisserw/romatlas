# Round 1 redirect handoff

Status: complete (attempt analysis/redirect/r001-a, resumed from an interrupted worker; no handoff existed).
Another disassembly/commentary cycle is warranted: proposals cover all 1522 unknown bytes (1517 non-weak).

## Scope
Commentary questions 1-8, leads L-001..L-006, all 50 unknown ranges, progression RAM contract (towers/caves/
bosses/ending). The prior worker's scripts were re-run statically to recover its frontier (it was about to run a
battle-kill trace); no completed experiment was replayed unchanged.

## Checkpoint
pass-001 (maps/pass-001.json, analysis/state.json unchanged), commentary game.asm sha 3f613e14...
input/game.nes, map, state, source and binary unchanged. Redirect changed only research/lead records.

## Verification
Static: bank-aware recursive descent (verify_code.py), exact-decode gap check (gapcheck.py), consumer extent
computations (owrows.py, inline scripts in proposals.json rationale), coverage check: proposals.py reports
1522/1522 unknown bytes covered, only intended kind changes (126 data->code bytes in P1).
Runtime: bounded traces through the configured binary (daemon tools/daemon.py -> run.py serve).

## Findings (details: analysis/redirect/r001-a/notes.md, proposals.json)
- L-001 resolved statically: AwardEnemyExperience ($FC2A) is referenced only by JSR at bank-4 $B848
  (EnemyHitCheck); no far entry, no bank switch -> $ACE9-$AFB0 (boss defeat) and $BE62-$BF1C (level-up) are
  bank-4 code. 126 bytes now typed generic Data inside them are code.
- Bank 0: overworld RLE rows exactly fill $8000-$9D12 (128 rows x 128 cells, contiguous); text structures exactly
  fill $9FBE-$BFEF (lengths, nibble table, two 6-bit streams, token stream, group table, computed ends match the
  next structure's hard-coded base).
- EncounterRecords 57x3 end at $CE8C; EnemyFormations 168 bytes end at the NMI handler $CF35.
  NoteLengthTableB block 2 explains $E3B7. Indexed tables at bank-2 $B647 and bank-5 $AA1A.
- 16 unreferenced code fragments (207 bytes) between code; 5 lone $60 bytes ambiguous.
- Gameplay: CellX/CellY ($C1/$C2) teleport + natural entry logic reached a cave and tower 0 (artificial).
  Commentary error: TestLandmarkFlag reports "enterable" when the landmark's GameFlags1 bit is CLEAR (trace).
  Cheat names (CheckCheatNameA/B) verified with normal input. WRAM is not debugger-writable (TK-004).
- L-003: no immediate far-call of indices $75/$76 exists.

## Leads consumed / produced
Updated: L-001 (verified-static), L-002 (consumed), L-003 (rejected), L-004, L-005 (partially consumed), L-006.
Produced: L-007, L-008, L-009, L-010 (ready, classification), L-011 (ready, gameplay/runtime).

## Proposals ready for disassembly (analysis/redirect/r001-a/proposals.json)
- P1 / L-007: code 0x12CF9-0x12FC0 (712) and 0x13E72-0x13F2C (187), bank 4 (8K 8,9); split existing data
  regions 0x12D49, 0x12EA9, 0x12FB3, 0x13E8C, 0x13F2A; boss palette data 0x12CDD-0x12CF8 (28); level tables
  0x13F2D-0x13F83 (3x29). Unknown gain 775.
- P2+P3 / L-008: bank-0 data, 18 runs, 386 bytes (+ optional labels/splits).
- P4 / L-009: 7 data ranges, 149 bytes.
- P5 / L-010: 16 code fragments, 207 bytes (Static, unreferenced; reachability not claimed).
- P6 / L-010 (weak): 0x0C555, 0x0DF1A, 0x194DA, 0x1D1CA, 0x18010 (1 byte each) - default keep unknown.
- Commentary: fix TestLandmarkFlag/FieldEnterLandmark wording; name $ACE9/$AFA3/$BE62 routines and tables; note
  cheat-name effects; EndingSequence ($6C) is called only from FileSelectMain (probably the opening scroll).

## Unresolved questions
- Runtime confirmation of $ACE9/$BE62 (static proof suffices for classification).
- P6 lone RTS bytes: code vs data.
- Ending trigger, tower 1-4 and boss progression; write-only variables (Q7); bank-6 page tables (Q8).

## Deferred work with reasons
- Battle-kill trace: the player has no weapon (EquipWeapon $FE gates the sword at $8618) and WRAM can't be
  patched (TK-004); next step is a shop purchase with normal input from snap_cheatB_overworld (L-011).
- Towers 1-4/bosses/ending: same weapon prerequisite; ending trigger unknown (no caller found for an ending scene).
- Q7 write-only variables: every remaining unknown range now has a structural disposition, so a read-watch would
  no longer change classification; low prospect.
- Q8 bank-6 page tables: no unknown bytes lie near them (bank-6 unknowns are code-bounded fragments); it only
  affects labels.

## Rejection review (for the items not proposed)
- L-003 claim "far entries 117/118 are code via another convention": decisive evidence = byte search for
  `A9 75/76 20 75 C0` (none) and illegal opcodes at the targets. Rules out immediate-index callers only; an
  indirect index writer is untested but no table of far indices is known. Keep generic data.
- P6 claim "lone $60 = dead RTS code": evidence = position after a barrier and before an entry; deadrts.py found
  no calibrating instance in classified code, and a single byte has no internal structure. Competing reading:
  filler data. Insufficient alone; reviewer may accept as source-level dead RTS. 5 bytes.
