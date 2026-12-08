# Commentary progress

## Round 1 commentary (2026-12-06) - complete for current source

- Input: checkpoint pass-002 (maps/current.json == maps/pass-002.json, map sha256 72c54984...).
  Prepared with `scripts/commentary.py prepare` (fresh rebuild byte-identical).
- Method: commentary/source/game.asm is produced from the frozen before/game.asm by
  analysis/tools/cmtbuild.py using the names/comments in analysis/tools/cmtnotes.py
  (labels, RAM/register/constant symbols, .org context for data/unknown blocks, split
  .incbin at table starts; no byte changes). Re-run: `scratch/cmt/build.sh` (builds into
  scratch, assembles with ca65/ld65, compares with input) then copy to source/.
  analysis/tools/cmtreview.py refreshes review.json from the built source.
- Scope reviewed: all 611 scaffold entries (439 Code, 18 Data, 1 Image, 153 Unknown).
  * ~190 RAM symbols (zero page, PPU buffer, palette, sound channel fields, 35 object
    arrays) + player-slot aliases; hardware/MMC3 register names; ROM table symbols.
  * All 166 JSR-called routines named with header comments; main states (35 entries),
    NMI handlers (6), bank 11/13 jump tables, PPU commands, object-script opcodes
    (ObjOp_XX/ObjOpX_XX from the decoded 256+54 entry tables), stage-script ops, text
    control codes, player special states, collision helpers.
  * 586 review units (documented routines/tables) recorded in review.json.
  * 94 handler entries carry generated "Mechanical summary (exact purpose not
    established)" comments (writes/calls/branches) instead of invented meanings.
  * Every Unknown block has a boundary note (bank lead) plus the list of classified
    code reads/jumps and decoded table entries that point into it.
- Remaining readability limits (not blocking, recorded for later rounds): 610 local
  branch labels keep address form (LC123, L13_A456) inside documented routines;
  inline comments are sparse (routine-header level); many object-script opcodes are
  explained only mechanically; several RAM names are marked tentative.
- Verification: `scripts/commentary.py verify` ok=true byte_identical=true
  (analysis/round1-commentary-verification.json); reading-after.asm refreshed.
- Changed interpretations vs phase 1: none structural. New facts: see
  analysis/handoffs/round1-commentary.md (bank roles, dispatch tables into unknown bytes).

## Round 2 commentary (2026-12-07) - complete for current source

- Input: checkpoint pass-003 (maps/current.json == analysis/state.json, map sha256 38ea1bdf...2604;
  262156/262160 bytes classified, 4 B Unknown = lead L012). The map changed since round 1, so the
  whole round-1 commentary directory was preserved first under analysis/round-1/commentary/
  (plus analysis/round-1/tools/ and analysis/round-1/scratch-cmt/), then `commentary.py prepare`
  built a fresh frozen baseline (before/, 737 scaffold entries, byte-identical).
- Method unchanged: commentary/source/game.asm is generated from before/game.asm by
  analysis/tools/cmtbuild.py with names/comments from cmtnotes.py (round 1) and the new
  cmtnotes_r2.py (round 2 additions and corrections, exec'd at the end of cmtnotes.py).
  Rebuild/compare: scratch/cmt/b.sh, then copy scratch/cmt/game.asm to commentary/source/.
  Review inventory: analysis/tools/cmtreview.py (carries round-1 credit by identical range).
  Generator changes: descriptive local labels (<Routine>_Loop/Skip/Return/Exit/Entry/Join),
  explicit LOCAL labels, region header notes (REGION_DOC), wrapped doc lines, CMT_ADDR=1
  address annotation for working listings (analysis/tools/cmtdump.py).
- Scope: all 737 scaffold entries reviewed (650 Code, 84 Data, 1 Image, 2 Unknown); 1199 units.
  460 entries carry round-1 credit (same range, re-checked), 277 are new/changed (round 2).
- New code (L009/L011) documented: all object-script opcode handlers (256 + 54 table entries) named
  ObjOp_XX_<Role>/ObjOpX_XX_<Role> with purpose/operand docs; movement-pattern commands;
  spawn/fire/spread/children machinery; off-screen deletion family; stage ops $E2-$FA;
  player special sequences $84-$BC (death, hit recoil, exit flights, area-end fade); PPU
  commands $08/$0C/$16/$18/$1A/$1C/$1E/$36; NtAddr_Step directions; arctangent core;
  bank-11 player effects 1-32; shot types 2-5; debug pad-2 routine (L011).
- New data (L010) documented: all 64 ranges have a label or a region header note (base-1
  tables explained), e.g. PatternVectorTable, PlayerEffectLo/Hi/Sfx, StageStartLo/Hi,
  OpX22_* tables, player animation/fire tables, DropSprites, RomSignature, $FF/$EA fills.
- Backlog: 0 mechanical summaries (was 94 + new), 0 address-only labels (was 610 + new);
  604 local labels use the documented role scheme, 276 hand-named local labels added this round; inline comments 32 -> 108;
  no raw absolute/zero-page operands remain (RAM, registers, tables symbolic).
- Renamed interpretations (evidence in source comments): DeathEffect -> PlayerEffect (bank-11
  handlers change power/speed/lives/invulnerability; reached from op $95 with ObjLink set by
  Obj_PickDrop - probably power-up items), SpawnDebris* -> SpawnDrop*, Obj_RandomIfFlagged ->
  Obj_PickDrop, Title_CopySprites/TitleSprites -> ScoreSprites_Init/ScoreSpriteBuf,
  AreaVariant -> AreaMusic, Player_ClampX -> Player_ClampY, ObjArr6DD -> ObjRefX,
  ObjArr6C9 -> ObjCounter3, ObjArr77D -> ObjBits, ObjArr7A5 -> ObjTileReadIdx.
  Corrected: ObjScriptHi bank bit (bit 7 set = bank 3, clear = bank 12), ObjOp_10 does not end
  the frame, ObjOp_21/22 roles, ObjOpX_21 tests Down (not Select), text-number operand at
  $C9D2/$CBD6 (round-1 OPER keys were off by one).
- Verification: `commentary.py verify` ok=true byte_identical=true, source sha256
  99088e8a8538bc8275cdf82a16e7dad7ae6d6eb641b3d7ed67fd331119e1550e
  (analysis/round2-commentary-verification.json); reading-after.asm refreshed with `read`.
  Final `audit` not run (editorial_audit pending, reserved for final acceptance).
- Remaining limits (not blocking): 604 role-scheme local labels are generic within their
  routine; many opcode/sequence meanings are mechanical (game role tentative); several RAM
  names stay tentative (see uncertainties.md).

# Round 3 commentary (input checkpoint pass-004)

- Map changed since round 2 (pass-003 -> pass-004: 4 bytes L012 Unknown -> Code/Static). The
  complete round-2 commentary was preserved under analysis/round-2/commentary/ (verified
  identical copy; also analysis/round-2/tools/ and analysis/round-2/scratch-cmt/) before
  `commentary.py prepare` made a fresh byte-identical baseline (737 scaffold entries).
  progress.md / uncertainties.md were carried forward and extended.
- Names/comments carried by physical address through the generator notes
  (cmtnotes.py + cmtnotes_r2.py) plus new analysis/tools/cmtnotes_r3.py and
  cmtnotes_r3_labels.py; review credit carried by cmtreview.py only for scaffold regions whose
  emitted source text is unchanged versus the round-2 source (541 carried, 196 round-3).
- New/changed in source: Player_FireSpecial_OrphanTail, NtAddr_StepA (L012, no caller known);
  PictureScreenPpuBlock / TextScreenPpuBlock with command-level decoding (L013) and the
  PpuBuf_AppendBlock block format; MS0C/MS0D/MS14/MS19/MS20/MS1F/MS0E, Area_Advance,
  NextAreaBlue, CastleStageMusic, Gameplay_CheckEnd and op $96/$FF $26 docs updated with the
  r2-a1 route facts; bank-5/7 consumer notes; ShotSlotCursor/ShotSpawnHP/ShotPrevY/ShotPrevX
  aliases in bank-13 shot code; SpawnDebrisObject -> SpawnSplashObject.
- Branch labels: ~395 role-scheme local labels replaced by hand names in the long routines
  (Shot_Type5, Map_DrawSplitRow/Map_StepRow, Snd_NoteMusic/NoteEffect/Envelope/WritePeriod/
  Play/LoopCommand/TogglePause, DrawObj_Piece, DrawSprites/DrawPrioSprites, PlayerSeq_80/90/
  98/A8/B8, Obj_SetVelocity*, Split*, Shot_Spawn/Move/Ground/Falling, ShotsUpdate,
  Gameplay_CheckEnd, Scroll_Update*, collision tests, MS state handlers, PPU commands,
  palette/score/map helpers ...). Remaining generic: 158 (+48 *_Return on RTS), all in
  routines with at most 3 local labels where the header comment explains the flow.
- Counts: 0 mechanical summaries, 0 address-only labels, 110 inline comments, 1203 units,
  737/737 scaffold entries reviewed; editorial_audit stays pending (final acceptance).
- Verification: `commentary.py verify` ok=true byte_identical=true
  (analysis/round3-commentary-verification.json); reading-after.asm refreshed with `read`.
- Deferred: none inside the current-source scope. Final audit reserved for final acceptance.

## Final acceptance
- L014 comments applied; 141 generic _Skip/_Loop/_Join labels renamed; editorial_audit reviewed; audit ok (737 regions, 1203 units), verify byte-identical, reading copy refreshed. See analysis/handoffs/final-acceptance.md.
