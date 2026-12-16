# Commentary progress

## Round 4 (2026-12-08), baseline pass-004 unchanged - final editorial fix

Status: **complete**. L-020 applied in notes/f3_e100.txt (scene-end chain after a boss:
CheckSceneExit, CheckWarpZones $E700, CheckExitZone $E8E8, SceneEndHandlers, StageIntroEnd,
BossSceneEnd $EA7D, StageClearScreen password 5431); uncertainties.md item closed. verify
byte-identical, reading copy refreshed, audit ok (763/1101). See analysis/handoffs/round-04-commentary.md.

---

## Round 3 (2026-12-08), baseline pass-004 (map sha 50f3236a...) - final acceptance

Status: **complete** for current-source readability over all classified source (pass-004,
100% classified, 763 regions); fresh verify byte-identical; final audit run (see handoff
analysis/handoffs/round-03-commentary.md).

### Rebase
- maps/current.json / analysis/state.json changed (f5249e70 -> 50f3236a), so the whole
  round-2 commentary was moved to analysis/round-2/commentary (plus tools-cmt copy and
  cmt_labels/linephys json) and `commentary.py prepare` built a fresh baseline (763 entries).
- commentary/notes/*.txt were copied back and re-applied by tools/cmt/gen.py; verify was
  byte-identical before any edit. All names/comments carried by physical key. review.json
  rebuilt by tools/cmt/review.py (763 entries, 1101 units).

### Edits this round
- Bank 0: replaced the wrong "stage data" / "does not match any other bank" notes. Bank 0 is
  an older build of bank 1 (7-byte insertion in bank 1 at $82D3); B0_HiddenItemCountPtrs /
  B0_HiddenItemListPtrs are now .word tables (29 words each); StaleCopy_Bank0 ($84F1-$9FFF)
  and StaleCopy_Bank0Hi ($A000-$BFFF) are the stale CHR ROM image (B0_UpperData removed).
- Sound: SndCmd_SetTimer note now says $F6 is observed (track 1, sound test); SoundStreams
  note gives the exact framing of UnrefSndSub1-3 and UnrefSndStream (labelled, commented).
  ChannelRoutines is now a .word table of new *_ReadStep labels (resume points).
- Scene end: SceneEndHandlers comment corrected (the old "DinoSectionEnd" entries are
  really $E9EA, now SceneEndNone = no transition screen; DinoSectionEnd is reached only
  from BossSceneEnd). StageIntroEnd/DinoSectionEnd/BossSceneEnd/StageClearScreen
  comments rewritten from the code and the boss-route observations.
- Split regions (L-019, 81 pieces): no label changes needed (no flow broke across the new
  boundaries); the source header explains Observed/Static and the RAM-patched routes;
  review.py's part-unit summary reworded.
- uncertainties.md updated (bank 0, $F6, unreferenced streams, kind $18, round-3 notes).

### Verification
- commentary.py verify: byte_identical true; reading copy refreshed; audit ok.

### Remaining / deferred
- None in classified source. Semantic unknowns: commentary/uncertainties.md.

---

## Round 2 (2026-12-08), baseline pass-003 (map sha f5249e70...) - final acceptance

Status: **complete** for current-source readability over all classified source (ROM is
100% classified in pass-003); final editorial audit run (see below).

### Rebase
- maps/current.json / analysis/state.json changed from the round-1 baseline (7600adb0 ->
  f5249e70), so the entire round-1 commentary was preserved under analysis/round-1/
  (commentary/ copy, tools-cmt copy, cmt_labels/linephys) and a fresh baseline was
  prepared (`commentary.py prepare`: 706 scaffold entries).
- Names/comments carried by physical key: commentary/notes/*.txt were copied and
  re-applied by tools/cmt/gen.py to the new frozen listing. Stale round-1 notes for the
  former unknown ranges were removed (tools/cmt/strip_notes.py) and replaced by
  commentary/notes/r2_regions.txt. review.json was rebuilt by tools/cmt/review.py from the
  regenerated source (all 706 entries / 1052 units reviewed).

### How to resume (supersedes the round-1 instructions below)
- Edit commentary/notes/*.txt, then `python3 tools/cmt/gen.py`, `commentary.py verify`,
  `python3 tools/cmt/review.py`, `commentary.py read`. review.py keeps editorial_audit.
- Do NOT run tools/cmt/b4tables.py any more: b4_tables.txt now carries hand renames
  (e.g. ObjKind01_S6_Pause, ObjKind16_PathRightDown) that it would overwrite.
- gen.py now drops a phase-1 label when a commentary label exists at the same region
  start, and accepts `C NAME value ; comment` constants.

### Scope of this pass
- New regions (pass-003, 37 regions): SndCmd_SetPeriod/SetTimer/PitchSlide,
  SndNoteEntryPtrs (rendered as .word with new NoteStep labels), ShiftLeft6,
  ending-screen nametables/palettes (operands now symbolic), SoundDataHi, the five
  StaleCopy_* blocks, HiddenItemCountPtrs/ListPtrs (.word), WeaponIconRecordsHi,
  HitboxLists, ObjBlinkWarpAbovePlayer/ObjBlinkInPlace (renamed from phase-1
  ObjHoldVertA/B), ObjKind13_StateAlt + ObjKind13_MoveRightToEdge, ObjMoveDown1,
  SaveObjTemps/RestoreObjTemps, DivideBy10, lone RTS/JMP bytes (notes).
- Redirect extent corrections: SfxHeaderPtrs = 26 words + SilenceTrackHeader ($8BBE) +
  SilenceStream ($8BD7); PitchEnvelopePtrs 15 words + PitchEnvelopes; VolumeEnvelopePtrs
  26 words + VolumeEnvelopes + SoundStreams ($8FA8) + MusicTrack1Header ($9028);
  HitboxListPtrs 34 words then SpriteRecordData ($80AA), SpriteSetFramePtrs ($8679),
  WeaponIconRecords ($9FB8); MusicHeaderPtrs as .word.
- Backlog: every bank-4 state handler (122) now has a comment written from its code;
  kind tables and helpers commented; kind-$16 path movers renamed; OBJ_AUX ($08)
  constant added; remaining fixed-bank/bank-2/bank-3 tables and secondary entries got
  short comments; ROM pointer operands for effect scripts, BossPlatformRecord and the
  transform flash palette are symbolic; undivided data blocks now have labelled notes
  (HiddenItemData, B0_UpperData, CpuVectors as .word).
- Corrections: SndChanFlags bits (0 explicit period, 1 period-high write, 2 direct timer,
  3 pitch envelope); Cmd_NoteLength clears bit 2 (not "period rewrite");
  ScreenC*/ScreenD* renamed EndingScreen1*/EndingScreen3*.

### Verification
- commentary.py verify: byte_identical true after the final edit batch; reading copy
  refreshed; audit result recorded in commentary/audit.json (see handoff).

### Remaining / deferred
- No classified range left without names/comments. Semantic unknowns are listed in
  commentary/uncertainties.md (enemy identities, picture contents, hitbox fields, unused
  stream bytes, B0_UpperData format).
- Branch labels are mostly address-based locals (@b_XXXX) with explanatory comments at
  routine level; this is deliberate, not pending work.

---

## Round 1 record (preserved)

## Round 1 (2026-12-08), baseline pass-001 (map sha 7600adb0...)

Status: current-source readability pass complete for all classified source; final
editorial audit still pending (reserved for final acceptance).

### How the source is produced (resume instructions)
- `commentary/source/game.asm` is generated by `tools/cmt/gen.py` from the frozen
  `commentary/before/game.asm` plus the hand-written notes in `commentary/notes/*.txt`
  (labels `@`, local labels `:`, end-of-line `>`, operand overrides `=`, data labels `D`,
  `.word` tables `W`, notes `N`, RAM `R`, constants `C`). Only labels, symbols,
  comments and equivalent `.word` directives are added; verify proves byte identity.
- (Round 1 wording, superseded below) To change commentary: edit the notes, run `python3 tools/cmt/b4tables.py` (only if
  bank-4 dispatch naming changes), `python3 tools/cmt/gen.py`, then
  `python3 /root/romatlas/scripts/commentary.py verify <ws>`, `python3 tools/cmt/review.py`
  and `commentary.py read`. Hand edits made directly to source/game.asm would be lost
  on the next gen.py run - either keep using the notes or stop using gen.py.
- Automatic rules in gen.py: branch/jump/call targets become labels (cheap `@` locals
  inside a routine, promoted globals when shared), RAM/hardware operands use ram.txt
  symbols, `lda #n / jsr SetPrgBank` uses BANK_* constants, pad masks after
  JoyHeld/JoyPressed loads use BTN_*, object field offsets (`ldy #n` before
  `(ObjPtr),y`, `(CurObjPtr),y`, `PlayerObj,y`) use OBJ_*/PLR_* constants.

### Reviewed scope (all regions in review.json: 690 entries, 986 units, status reviewed)
- Fixed bank 7 ($C000-$FFFF): every routine named and commented (reset, main loop,
  scene setup/exit/warps, MMC1 helpers, NMI, scrolling/column streaming, palette fades,
  player physics/poses/weapons, BG collision probes, effects, shots, enemy shots,
  items, object damage, transformation, scene tables, vectors).
- Bank 4 (object engine): helper library named/commented; 34-entry kind table and
  30 state tables rendered as `.word` tables; kinds summarised; state handlers named
  from their helper usage (see uncertainties.md).
- Banks 0/1 (platforms, unused hidden-item check), bank 2 (sound driver, command set),
  bank 3 (title/menu/password/cheats/cut-scenes/ending), banks 5/6 data heads.
- Unknown ranges: every phase-1 unknown block carries a boundary/role note with lead id.

### Names/interpretations changed during the pass
- $D0 is `ReturnBank` (banked callers store their bank before sound helpers), not
  "current PRG bank" as the disassembly handoff said; it is also the mapper pointer high byte.
- PlayerForm ($5B): 0 = dino (Cyborgasaurus), 1 = on foot (scene records + round-1 observation).
- $A3 is `BossDefeated` (set when the sprite-set-$19 object dies), not a continue flag.
- Thunks $C003-$C00F are BG collision probes; $C03F is UpdateSound (not "PlaySound").

### Verification
- Last verify: byte_identical true (see commentary/verification.json); reading copy refreshed.

### Remaining / deferred
- No classified range is left without names/comments. Bank-4 per-state inline
  comments are sparse (states explained by kind summaries and mechanical names).
- Redirect questions RQ-1..RQ-5 in analysis/handoffs/round-01-commentary.md.
