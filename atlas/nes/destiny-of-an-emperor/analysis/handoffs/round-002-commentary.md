# Round 2 commentary handoff

**Status: COMPLETE** for the current-source readability scope on checkpoint pass-002. Not interrupted.
Final editorial audit not run (reserved for archive acceptance); editorial_audit stays pending.

## Baseline / preservation
- Maps changed (pass-001 -> pass-002, map/state sha256 6644df9b...dd1a), so the whole round-1 commentary was
  preserved at analysis/round-1/commentary/ (identical copy, incl. source, review.json, reading copies) and its
  scratch tools at analysis/round-1/scratch-tools-commentary/; `commentary.py prepare` then built a fresh
  byte-identical baseline (2240 scaffold entries) from pass-002.
- Carry by physical range (analysis/scratch-tools/commentary-r2/carry.py): 1266 identical regions reuse their
  round-1 blocks and review credit; 974 new blocks (formerly unknown ranges, region-451 split at 0x35742, 6
  residual unknown ranges). Renamed round-1 identifiers were propagated into carried summaries (build_review2.py).

## Scope covered
- All new code (~9.2 KiB): bank 7 prologue/ending+credits, bank 8 sound commands, bank 13 event library and
  ~150 event / NPC-setup / text-call scripts, bank 14 search, inventory, shop, inn, food merchant, reserve office,
  status screen, victory rewards, battle intros, thunder code, warps, fixed-bank gaps and far-call helpers.
  Every routine has a descriptive name and header; every branch target has a condition/phase label (no generic
  _Loop/_Skip labels remain; only single _Return/_Done exits). Raw control-flow targets: 0.
- RAM-executed inline routines: all 59 blocks + continuation parts carry decoded listings with symbols
  (bank-tracked), FarCallReturn resume words are `.word Label-1`.
- Data: every data block has a role/format comment (structure templates; consumer tables name their reading
  routines; 227 stale "consumer/format not yet resolved" notes and 31 "indexed loads" notes replaced).
  Inline message words carry decoded text (character map inferred from the bank-9 font).
- RAM symbols added consistently (Gold, Food, Experience, PartyLevel, MemberMaxSoldiers, ReserveGenerals,
  LiuBeiCastle/LiuBeiMoveTarget, MapNpcFlags2, TacticPoint*, WarpRecordFlags, MapEnterFlag, VramListPtr,
  prologue/ending locals); wrong round-1 names fixed (food consumption was misnamed as encounters).
- 16 unknown bytes: explicit notes at each range (lead L020).

## Readability assessment
Good: the event scripts read as named story beats with decoded dialogue next to each message call; shop/inn/
reserve/reward/warp logic is documented at routine level with symbolic RAM and table operands; RAM routines are
readable without a separate disassembler. Weaker: many bank-13 NPC-setup names are mechanical (object/flag
numbers) because map names and flag meanings are not decoded; large data banks (map blocks, sound sequences,
tilesets, text) are documented at structure level, not per record.

## Verification / artifacts
- `commentary verify`: ok, byte_identical true; game.asm sha256 6a18e895e451aa90b0fc8b4b9330e399bf7624d11edd7d2341aea1529c8db82c
  (commentary/verification.json).
- Source: commentary/source/game.asm (30.9k lines); reading copy refreshed: commentary/reading-after.asm.
- Inventory: commentary/review.json - 2240/2240 entries reviewed, 1621 units, editorial_audit pending.
- Notes: commentary/progress.md, commentary/uncertainties.md. Scratch: analysis/scratch-tools/commentary-r2/
  (carry.py, symbolize.py, inline.py, ramblocks.py/ramcont.py/ramsym2.py, apply.py + specs/, gendata.py +
  datatpl.py, tablenotes.py, text.py/vlist.py decoders, build_review2.py, audit_*.py).

## Unresolved meanings / structural questions for redirect
- L020: 16 unknown bytes (0x1D2D3, 0x38A88, 0x3C1BE-0x3C1C2, 0x3E9AF, 0x3FAF0-0x3FAF5, 0x3FE1A-0x3FE1B) -
  code-vs-filler undecidable without runtime evidence.
- L012/L019 candidates without callers (listed in commentary/uncertainties.md); an indirect-vector search
  (window $F8 codes, message $F8/$F9 codes, NPC record pointers - now decodable with text.py) could confirm
  reachability; e.g. Window_JingZhouFreed (13:$ADFA) looks like a window callback.
- Bank 9 small tables $B700-$B9D7, generic data blocks (L016) and bank-12 $8A00-$8B14 tables: consumers not
  identified.
- Text: the font tiles for q and some punctuation are not confirmed; a runtime screen capture of a few messages
  would settle the character map (bounded check).
- Map ids/names, MapNpcFlags/MapNpcFlags2 bit semantics and GeneralFlags $90/$98 difference remain tentative.

## Remaining gaps
None in the current-source readability scope. Whole-ROM classification unchanged (16 bytes unknown, separate
requirement); final editorial audit pending.
