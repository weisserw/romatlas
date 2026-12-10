# Commentary progress

Round 1 commentary (baseline pass-001) is preserved in full under
analysis/round-1/commentary/; round 2 (baseline pass-002) under
analysis/round-2/commentary/; round 3 (baseline pass-003) under
analysis/round-3/commentary/; round 4 (baseline pass-004) under
analysis/round-4/commentary/.

## Round 5 (2026-12-10), baseline pass-006 — final editorial acceptance, complete

- Preservation: the whole round-4 commentary was copied to analysis/round-4/commentary/
  (diff -r identical) and then a fresh `commentary.py prepare` was run from pass-006
  (byte_identical true, 1401 scaffold entries, same ids/offsets/kinds).
  - notes/, tools/, review.json, uncertainties.md and progress.md were carried over.
  - Before any edit, the carried build reproduced the round-4 game.asm byte for byte.
  - The only change in before/ was the map label at bank 8 $86B0.
- Edits: notes/13-boss.txt, 14a-core, 14c-items, 15a-modes, 15b-play, 00-ram,
  00-bank0, 00b-sound, 12a-objects, 92-data and 93-residual. There is also a new
  file, notes/96-final.txt, which holds the new labels, the #</#> operands and the
  table-split region notes.
  - The tools/build.py file header was updated.
  - Details are in commentary/editorial-audit.md: L032, the boss world 4-7
    findings, StatusBarNametableRle, the VramCmd_AttrNt2000/2800 rename, the
    SceneObjectLists sub-labels, 32 symbolised pointer pairs, stale names and
    TitleSeqCounter.
- Counts:
  - 942/942 entries named, 825 local labels, 274 data labels, 429 headers.
  - review.json: 1401 entries and 1214 units, all reviewed.
  - editorial_audit reviewed.
- Verification:
  - `commentary.py audit` passed: 1401 regions, 1214 units, fresh verify
    byte_identical true, and the reading copy was refreshed.
  - Source sha256 5a882573...; analysis/current-audit.json written.
- Remaining items are semantic or reachability only (uncertainties.md).

## Round 4 (2026-12-10), baseline pass-004 — complete (editorial audit not run)

- Map changed (pass-003 -> pass-004, evidence/confidence only): round-3
  commentary copied to analysis/round-3/commentary/ (diff -r identical), fresh
  `commentary.py prepare` (byte_identical true, 1401 entries, scaffold and
  before/game.asm identical to round 3).  notes/, tools/, review.json,
  uncertainties.md carried; the unchanged rebuild reproduced round-3 source
  byte for byte before edits.
- L030: bank 8 $86B0 renamed BossBonusDisplayTemplate in source (map label
  StatusBarTemplate noted as misnomer); header rewritten (count, 7 records,
  one-frame frame list +$1D-$1F, tiles $D7 "ts"/$D5 "P", drawn through type-$27
  animation 1 = $6F1D).  New data label AnimList_Type27 (bank 2 $83D2).
  RamVramCmd, RoundStartMode header/comment updated.
- L031: BossDefeated_Explode now cites the $E0DB generic setter (new inline
  comment there); StateList_Type27 and the bank-13 file note record the
  artificial S009/S010 runs (states 4/5/11 for worlds 2/3/9).  Tally rewritten:
  100 points (ScoreTable entry 4) per frame, one-hundred countdown with borrow,
  count byte hides leading zeros; three new inline comments.
- uncertainties.md: former questions 1-2 resolved; only the reachability
  question remains.
- Counts: 942/942 entries named, 825 local labels, 259 data labels, 429
  headers; review.json 1401 entries + 1199 units reviewed; audit pending.
- Fresh verify: ok, byte_identical true (source sha256 0bcb7ae1...).  Reading
  copy refreshed.

## Round 3 (2026-12-10), baseline pass-003 — complete (editorial audit not run)

- Map changed (pass-002 -> pass-003: role/label changes only, no code/data
  change).  The whole round-2 commentary was copied to
  analysis/round-2/commentary/ (diff -r identical), then a fresh
  `commentary.py prepare` (byte_identical true, 1401 scaffold entries).  notes/
  and tools/ carried over unchanged in method (keyed by bank:CPU = physical
  identity); build reported no boundary conflicts.
- Affected records re-reviewed and rewritten: StatusBarTemplate (boss-arena
  bonus display, palette claim removed, span trimmed to $86AF, RamVramCmd RAM
  note, RoundStartMode header/inline, label RoundStartMode_CopyBonusTemplate,
  BossDefeated_FlyAway header); bank 1 $A000 pattern-9 terminator and
  NoiseDrumPattern12; bank 0 $9F96 drum patterns 5-11; TextFadeStepTable /
  TextFadeColour1-3 split regions; SceneNametableRleB ($E8CC) and $B780 sharing;
  three blank level columns ($8231 bank 4, $8000 bank 6, $A8EC bank 13); seven
  lone RTS (L027 reasoning); LevelHeaderTable +30/+31 padding (L028).  New
  region notes replace raw phase-1 evidence dumps on the split regions.
- Readability sweep: remaining raw absolute operands replaced (TitleSetup copy
  -> TitleVramCmdB-1/RamVramCmd-1, ObjDefeatedPlace -> TypeSizeOffsets+9,
  DecodeMapColumn_SliceLoop -> new data label ColumnSliceTable); only the
  deliberate `lda z:$ff` remains.  Headerless labels after region splits were
  checked: all are continuations/branch targets inside headed routines.
- Counts: 942/942 entries named, 825 local labels, 258 data labels, 429
  headers; review.json 1401 entries + 1198 units, all reviewed;
  editorial_audit pending.  verify byte_identical true; reading copy refreshed.

## Round 2 (2026-12-09), baseline pass-002 — complete (editorial audit not run)

### Method (resumable)
- The map changed (pass-001 -> pass-002), so the whole previous commentary was
  copied to analysis/round-1/commentary/ and a fresh baseline was prepared
  (`commentary.py prepare`, byte_identical).  tools/ and notes/ were carried
  over; notes are keyed by bank:CPU address = physical identity, so names and
  comments carried by physical range.  Stale region notes for formerly unknown
  ranges were rewritten; no carried note pointed at a changed instruction
  boundary (build warns otherwise).
- source/game.asm = tools/build.py applied to before/game.asm.  Round-2 build
  additions: phase-1 map labels become data labels; `span LO HI text` and
  `evnote REGEX => text` give one-line roles to data regions; continuation
  entries no longer get a misleading "separately entered" note; study view
  fixed.  tools/gen_levelspans.py writes notes/91-levelmaps.txt from the
  redirect level parse; tools/checklabels.py flags label directives that are
  not branch targets (3 intentional round-1 fall-through labels remain).
- Rebuild: `python3 commentary/tools/build.py`; review: `python3
  commentary/tools/review.py`; then `commentary.py verify` / `read`.

### Scope covered (whole ROM, 100% classified)
- New code: sound-driver jump block, envelope command $FC, special commands
  $80-$8C, stream commands $D5/$D9/$DD/$DE/$E1/$E2/$E7/$EA/$EB, all 30 effect
  scripts (named by PlaySound callers) and their records (00b-sound.txt);
  bank-13 boss handlers (13-boss.txt); bank-12 $977A (UnusedFloater_Run);
  residual code bytes (93-residual.txt, OrphanRts_* etc.).
- New data with formats: LevelHeaderTable (32-byte layout), level map
  structures in banks 4-11/13 (84 spans), SongTable/song headers/streams
  (71 labels), sound tables, NoiseDrumTable/patterns, animation data formats
  (AnimTablePtrs), bank-3 nametable RLE streams, card world blocks, story
  messages and text templates, TextFade tables, title data, palette sets,
  StatusBarTemplate, demo input, bank-12/13 operand tables (92-data.txt).
- Depth gap closed: every derived _Skip/_Cont branch label in the ROM now has a
  descriptive name (banks 0, 2, 4, 8, 12, 13, 14, 15; 94-depth.txt and
  95-fixed-depth.txt), with inline comments on the non-obvious steps
  (551 inline comments, was ~65).  150 `_Loop`/`_Return` labels keep their
  routine-derived names (self-descriptive).
- Names changed: Sfx_XXXX -> SfxNN_Role (e.g. Sfx_9575 -> Sfx0A_JumpStart);
  SndStreamCmdTable (map) -> SndSpecialCmdTable; BossVars -> six named RAM
  bytes; AttackSpeedTable -> AttackOffsetY (it is a Y offset); Tbl_CExx/CFxx
  -> Attack*/Form* tables; envelope commands are $FC-$FE (round-1 text had them
  shifted by one); SndNoiseNote octave test was inverted in round 1.

### Counts
942/942 code entry points named, 825 local labels, 257 data labels, 338 RAM
symbols, 429 routine headers, 551 inline comments; review.json 1397 scaffold
entries + 1197 units, all status reviewed; editorial_audit pending.

### Verification
- Fresh `commentary.py verify`: ok true, byte_identical true
  (commentary/verification.json).  Reading copy refreshed (reading-after.asm).

### Deferred / unresolved
- See uncertainties.md (8 redirect questions, incl. low-confidence residual
  code decisions).  Final editorial audit reserved.
