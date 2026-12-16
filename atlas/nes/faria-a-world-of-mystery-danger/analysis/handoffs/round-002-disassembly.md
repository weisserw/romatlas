# Round 2 disassembly handoff

Status: complete for this pass; ROM incomplete (5 weak bytes unknown). Next: commentary on pass-002, then redirect.

## Scope
Verify and apply redirect r001-a proposals (L-007..L-010), bounded L-011 gameplay attempt.

## Checkpoint / verification
- pass-002: maps/pass-002.json, generated/pass-002, analysis/pass-002-verification.json:
  validate ok, generate ok, verify ok, byte_identical true. State analysis/state.json (1152 regions); maps/current.json.
- ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown) - rounded, not complete.
- Per-bank table: analysis/progress.md "Round 2 disassembly".

## Findings
- L-007 applied: BossDefeatSequence $ACE9 / ShiftExplosionSlots $AFA3 / LevelUpCheck $BE62 (bank 4, Static code;
  126 data bytes reclassified), BossPaletteTable, LevelMaxHP/Attack/DefenseTable ($BF1D/$BF3A/$BF57).
- L-008 applied: OverworldMapRows; text structures (TextLengthTable, WordLengthNibbles, LiteralText6bit,
  DictionaryText6bit, TextTokenStream, TextGroupTable) with recomputed exact extents.
- L-009 applied: EncounterRecords, EnemyFormations, NoteLengthTableA/B, CureMask, small generic blocks.
- L-010: P5 16 fragments applied as Static code; P6 rejected (left unknown).
- Commentary to-do: new map labels above (commentary previously named some: TextLengthTable, TextGroupTable,
  EncounterRecords, EnemyFormations, NoteLengthTableA/B, CureMask, BossPaletteTable - same names reused); comment the
  new code (bank 4 boss defeat/level-up, 16 fragments); correct TestLandmarkFlag wording (redirect finding).

## Unresolved
- 5 lone $60 bytes: phys 0x0C555, 0x0DF1A, 0x18010, 0x194DA, 0x1D1CA. Rejection review: claim "dead RTS code";
  decisive evidence: exhaustive search of relative branches/absolute operands in classified code and the far-call
  table found no reference; rules out direct references only. Competing reading: filler byte. Single byte has no
  internal structure -> insufficient. Revised test: find a computed-jump/RTS-trick table whose entries (target-1)
  point to $8544/$9F09/$7FFF/$94C9/$D1B9.
- Runtime confirmation of $ACE9/$BE62 (static proof suffices for classification).

## Deferred / gameplay
- L-011 (S7): from snap_cheatB_overworld entered the start town with normal input; visited inn, item shop, magic
  shop, pharmacy, lore house (looping story). Weapon shop not found. Weapon shop record (items $00-$02, 30/150/400
  gold) at bank-5 phys 0x1755D. Next: resolve shop-script -> door mapping (bank 5 script pointer tables $B3DE/$B3F6),
  buy+equip, trace a kill, then towers/bosses/ending (S4d/S5/S6). Deferred: weapon door unknown, further blind town
  walking had diminishing returns.

## Leads
Consumed: L-007, L-008, L-009. Updated: L-010 (partially-consumed), L-011 (partially-consumed). Produced: none.
Toolkit: no new toolkit issues found this pass (existing TK-001..TK-004, analysis/toolkit-issues.md).
