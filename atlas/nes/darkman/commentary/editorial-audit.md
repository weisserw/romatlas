# Commentary editorial audit (round 4, final acceptance)

## Scope
- Input checkpoint pass-004 (maps/pass-004.json == maps/current.json == analysis/state.json,
  map_sha256 c198ddeb...). Only change vs pass-003: the 3 former Unknown bytes became 1-byte
  Manual-fallback Data regions (see the separate section below).
- Source: commentary/source/game.asm, rendered by tools/cm.py from commentary/before/game.asm
  (pass-004 baseline) + commentary/annotations/*.txt. Review inventory: commentary/review.json.
- Prior commentary (round 3b, pass-003) preserved verbatim in analysis/round-3b/ before re-preparing.
- Review credit was carried by (offset, length, kind) from analysis/round-3b/commentary/review.json:
  1068 entries carried unchanged, 14 carried and revised by this audit, 3 changed in pass-004 and
  re-reviewed. No whole-source cosmetic rewrite; carried prose was revisited only where a mechanical
  check or the map change pointed at it.

## Mechanical checks run
1. Inventory: 1085/1085 scaffold entries and 1196/1196 units status=reviewed, each with a summary
   and source locations; every location is game.asm:N inside the file on a non-blank line, and
   unit locations point at the unit's label (or the region header for continuation units).
2. Raw RAM operands ($0000-$07FF without a symbol): 0. The 6 hits of the check are symbolic
   table expressions (PatternCmdAddrLo-$80 etc., command-number bias), not raw addresses.
3. Raw ROM operands: 11 remaining, all explained in place: 8 x `inc a:$ff84` (MMC1 reset
   self-INC in every stub copy), `jsr $8000` and `lda $B279,y` / `lda $B2B9,y` (switched-bank
   targets not resolved statically; listed in uncertainties.md). The $B2B9 read had no note:
   fixed (note added).
4. Generic / address-style labels: 0 Tbl_/Loc_/L_xxxx/sub_/region_ names and 0 @skip labels.
   146 @loop/@loopN labels remain on backward branches (routine-local; loop purpose is in the
   routine comment). Of 1711 branch labels 610 are hand-named; the rest are derived from the
   target's first operation (e.g. @readObjXLo, @setOamBuffer) - mechanical but not misleading.
   Renaming them all would be a cosmetic rewrite and was not done.
5. Duplicate stacked comments: 0 identical adjacent comment lines. Repeated lines are deliberate
   per-region kind notes (jump tables, music data, CHR, vectors, stub copies, shared fighting-enemy
   phases). One new stacking was prevented: the pass-004 generator line on the 3 fallback bytes is
   suppressed by tools/cm.py because the fuller head comment replaces it.
6. Routines without own explanation: units whose name is not mentioned in any comment and that
   have no comment directly above. Found 125; most are inside commented groups (MMC1 stub copies,
   target-init / object-init / sound-command handler groups, far-call trampolines, labelled table
   columns under a table head). Real gaps fixed (annotations/r4_editorial.txt): StoryNoOp,
   HideSprite0, TypeHiScoreSuffix, InitGameOverObjects, AnimateGameOverObjects, JumpToPtrPhoto,
   JumpToPtrPhoto2, JumpToPtrB, TestAimOverTarget, RegisterRopeAnimatedTiles, the bank-7 MMC1
   serial writers, the name-entry cursor tables (EntryCursorShape/Tiles/Attrs) and ResultTextTiles.
7. Stale wording: searched for "unclassified", "unknown byte", "Unknown region", "pass-003 map";
   the 3 source notes and commentary/uncertainties.md were rewritten for the Manual fallback.
   Historical round notes in progress.md (e.g. "9 remaining unknown bytes" in round 2) are kept
   as history.
8. Fresh `commentary.py verify` (byte-identical) after each edit batch, and `commentary.py audit`.

## Findings and fixes
- Contradictory name: bank 0 $8E1A `HideSprite0` writes Y=$F8 to all 64 OAM entries; renamed
  `HideAllSprites_B0` (bank-0 copy of HideAllSprites).
- Generic branch label: bank 2 $9390 `@returnValue` (returns 0 = no overlap) renamed `@outsideBox`.
- Missing structures: EntryCursor tables (2 shapes x 56 cells, 8x7 grid) and ResultTextTiles
  (2 pages x 56 cells, page selected by ResultTextIndex) now have format notes.
- Missing routine comments: listed in check 6; each now states inputs/outputs and effect
  (e.g. AnimateGameOverObjects returns carry set when slot 1 passes the screen bottom, which ends
  the game-over scene; TestAimOverTarget returns A=$FF inside the box).
- Misleading certainty on the fallback bytes: source no longer says "unclassified"; it says the
  bytes are generic Data only by a user-directed fallback and may equally be RTS opcodes.
- No wrong boundaries found: region boundaries come from the map; the only boundary change is
  the 3 single-byte regions, whose rendering was checked in the diff against round 3b.

## Remaining explained uncertainties
See commentary/uncertainties.md: object-type identities, DefeatCounter0327 / PickupCounter0402 /
Bonus033B consumers, InstrumentTableAlt users and table extents, RopeAnchorX and class-2 grab
tile meaning, bank 2 $AF6E/$BD47 roles, bank 7 $FD91-$FE2C (probable sample continuation),
switched-bank operands ($8000 section decoder, $B279/$B2B9 HUD tiles), whether a pit fall shares
the out-of-bounds kill path, the remainder of the bank-1 $AF89 region after the two result-text
pages, and GameOverAnimDelays' exact step format (tentative: duration, X step, Y step).
These are documented interpretations or open questions, not skipped work.

## User-directed Manual fallback (NOT proven classification)
Physical 0x001EA (bank 0 $81DA), 0x184DC (bank 6 $84CC) and 0x1EF1D (bank 7 $EF0D) are each a
lone $60 directly after a terminal instruction. Through pass-003 they stayed Unknown because a
$60 there is materially ambiguous (unreferenced RTS opcode vs. $60 blank-tile/fill byte) and the
rejection reviews (analysis/handoffs/round-02-redirect.md, round-03-redirect.md) found no branch,
jump, pointer, RTS-trick, table or RAM-copy reference. In pass-004 they are 1-byte generic Data
(provenance Manual, confidence 0.1, no label) only because the user explicitly authorized this
fallback for this batch. They were not observed and not statically proven to be data; their
meaning is unknown and they may equally be dead RTS bytes. The map's "0 unknown bytes" depends on
this fallback and must not be read as evidence-backed whole-ROM classification. Source comments
at each byte and review.json entries region-1098/1099/1100 say this; see analysis/progress.md
"Round 4 user-authorized residual fallback".
