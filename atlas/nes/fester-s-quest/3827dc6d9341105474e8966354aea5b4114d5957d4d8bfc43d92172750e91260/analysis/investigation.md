# Investigation ledger

## Round 1 / disassembly (2026-12-14)

Method: static recursive descent with workspace helper tools/sdis.py (fixed bank 7 always at
$C000; window bank tracked from `lda #n / jsr SetPrgBank($C9D2)` and observed contexts;
bank-changing routines computed transitively: $C18A, $C9D2, $D1C3, $DD69, $E12D, $E840, $E871;
$C168/$C179/$CA86 save and restore $C8 and are treated as bank-preserving; `jsr $C072` is the
inline jump-table dispatcher, tables accepted only when their extent ends at the lowest
same-bank target or at the next independently discovered instruction). Observed roots from
traces/contexts-A1..A3.json. Gap classification by tools/build_map.py + tools/gaps.py.

Outcomes:
- Code: 10,306 instructions / 22,732 bytes; no boundary conflicts; all 3,978 observed opcode
  addresses fall inside the static set (gameplay added only 2 bytes beyond static discovery).
- 4 inline jump tables: fixed $CF62 (9), bank4 $8011 (6), bank6 $AD33 (6), bank6 $84C5 (33).
- Data: banks 0-2 are area-map data banks (selected by $D1BF/$DD65 via $CB); per-bank tail
  structure ($xFF0 bytes FF 00 80, reset stub $xFF3, vectors $xFFA) identical in all 8 banks.
- Gap data rule: pieces between code with no plausible code run (>= 6 official instructions,
  RAM/PPU/APU/ROM-only absolute operands, no opcodes absent from this game's code such as
  php/plp/sed/cli/txs/rti/bvc/bvs/(zp,x), no 3 consecutive branches, aligned branch targets,
  branch share <= 35%) and >= 3-10% unofficial/BRK bytes became generic Data. Code-like runs
  were left unknown. Every code region bordering data ends in rts/rti/jmp or jsr $C072.
- Text: two PPU string lists in bank 4 ($A817, $A9AC) classified as Data.
- Unknown residue: 1,206 bytes in 45 ranges (see analysis/leads.json L-001..L-005).

Not attempted / deferred: semantic decoding of map/music/sprite data (L-007); house interiors
and other bosses (L-006).

## Round 1 redirect (attempt analysis/redirect/r1-a1/)
- Target: all 45 unknown pieces (1,206 B) from pass-002. Methods: bank-preserving trampoline
  correction of tools/sdis.py (rerun_sdis.py), independent sound stream walk (sndwalk.py),
  consumer-format extent checks (verify_data.py), artificial object spawns and boss 1-5 entry
  (rt_objects.py). Outcome: ready proposals for 1,205 B (L-001..L-005, L-008..L-010, L-012);
  bank 5 $8244 (1 B) deferred. Details in analysis/handoffs/round-1-redirect.md.

## Round 2 / disassembly (2026-12-14) — checkpoint pass-003
- Method: applied the round-1 redirect recipes. tools/sdis.py: $C18A/$D1C3 added to PRESERVING and
  preserving trampolines no longer propagate changer status (L-002). tools/build_map.py: extra static
  roots $8631 (bank 4), $C00D, $C0F1 (EXTRA_ROOTS, evidence per root), accepted consumer-bounded data
  pieces (ACCEPTED_DATA, L-003/L-008/L-010/L-012), WhipSwingSounds (L-009). Round-1 tool copies kept
  in tools/round1/.
- Verification of pass-003 against pass-002: only previously unknown bytes changed (0 kind or
  provenance changes on classified bytes; 0 labels lost); all 207 rerun instructions (464 B) of
  analysis/redirect/r1-a1/rerun_added.json are instruction starts in the map; every new or extended
  Code region decodes with official opcodes to its exact end, and regions not ending in rts/jmp fall
  through into adjacent Code; new code provenance Static (Observed bytes unchanged at 8,520);
  bank contexts b4 [8,9,14,15], b6 [12,13,14,15], fixed [-,-,14,15]; all new data pieces sit in
  Static Data regions whose evidence names the piece. map validate ok; verify byte_identical.
- Gameplay: building maze 0 entered artificially through the UseKey contract
  (analysis/captures/round2/house_entry.py/.json, house-entry.png): all 1,378 fetched ROM opcodes
  lie in Code; no fetch at $8244.
- Residual: bank 5 0x14254 ($8244, 1 B, $60 after `jmp $817C`) unknown; no new evidence or method.

## Round 2 redirect (attempt analysis/redirect/r2-a1/) — checkpoint pass-003
- Target: bank 5 0x14254 ($8244, 1 B). Premise review of the round-1 deferral plus reference forms
  not previously recorded (data words, immediate pairs/RTS-trick pushes, indexed and (zp),y bases,
  page readers, duplicate byte context) and ROM-wide idiom censuses (dead-after-terminator,
  `jmp/rts` layouts, inter-code non-code regions, padding values). Result: no reference or consumer;
  neither "unreachable RTS" nor "orphan data byte" has ROM precedent; the only discriminator is the
  byte value itself. Rejection review upholds unknown (L-013 blocked); details in
  analysis/handoffs/round-2-redirect.md.
- Gameplay: building mazes 1-5 visited artificially by RAM patch inside maze 0 (mazes.py); all
  fetches inside Code, none at $8244.

## Final acceptance (2026-12-15) — checkpoint pass-004
- User-directed manual fallback (explicit batch-only authorization for <=10 residual bytes): bank 5
  0x14254 ($8244, 1 B) annotated generic Data with unknown meaning, Manual provenance (region 607,
  b5_ManualFallbackByte_8244). Not an observed or statically proven data role; the round-2 rejection
  review's ambiguity (possible unreachable RTS vs orphan data) is unresolved and preserved above.
  No further research performed (user instruction). L-013 closed for classification by fallback only.
