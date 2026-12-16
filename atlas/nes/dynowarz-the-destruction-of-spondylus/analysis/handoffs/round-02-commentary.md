# Round 2 commentary handoff (final editorial acceptance)

- Input: checkpoint **pass-003** (map sha256 f5249e70..., 100.00% classified, 0 unknown).
- Status: **complete**. All classified source meets the naming/comment standard, a fresh
  verify is byte-identical, the reading copy is refreshed and the final audit passed.
- Verify: `commentary.py verify` -> ok, byte_identical true (commentary/verification.json).
- Audit: `commentary.py audit` -> ok, byte_identical true, 706 reviewed regions,
  1051 reviewed units, editorial_audit reviewed (commentary/audit.json); reading copy
  commentary/reading-after.asm refreshed by the audit.
- Classification unchanged by commentary (100.00%).

## Rebase
- The map had changed (7600adb0 -> f5249e70), so the whole round-1 commentary was preserved under
  analysis/round-1/ (commentary/, tools-cmt/, cmt_labels/linephys json) before
  `commentary.py prepare` built a fresh baseline (706 scaffold entries).
- Names, comments and review credit were carried by physical key: the notes
  (commentary/notes/*.txt) were re-applied by tools/cmt/gen.py to the new listing. Only the stale
  "Unknown (lead L-00x)" notes and the wrong-extent table notes were replaced
  (tools/cmt/strip_notes.py + commentary/notes/r2_regions.txt). Resume instructions:
  commentary/progress.md (do not rerun tools/cmt/b4tables.py).

## Scope
- 37 new regions: SndCmd_SetPeriod ($F4/$F5), SndCmd_SetTimer ($F6), SndCmd_PitchSlide ($FD),
  SndNoteEntryPtrs (.word with new *_NoteStep labels), ShiftLeft6, ending-screen nametables
  and palettes in 8K bank 7 (LoadEndingScreen1/2 operands now symbolic), SoundDataHi, the five
  StaleCopy_* build leftovers, HiddenItemCountPtrs/ListPtrs (.word), WeaponIconRecordsHi,
  HitboxLists, the unreferenced bank-4/fixed fragments (ObjBlinkWarpAbovePlayer,
  ObjBlinkInPlace, ObjKind13_StateAlt, ObjMoveDown1, SaveObjTemps/RestoreObjTemps,
  DivideBy10, lone RTS/JMP bytes).
- Known issues fixed: SfxHeaderPtrs is 26 words, followed by SilenceTrackHeader ($8BBE) and
  SilenceStream ($8BD7); PitchEnvelopePtrs (15 words) / PitchEnvelopes; VolumeEnvelopePtrs
  (26 words) / VolumeEnvelopes / SoundStreams ($8FA8) / MusicTrack1Header ($9028);
  HitboxListPtrs is 34 words, then SpriteRecordData, SpriteSetFramePtrs ($8679) and
  WeaponIconRecords ($9FB8). The corrected contracts are reflected in the source:
  ReturnBank ($D0, not the current PRG bank), PlayerForm ($5B), BossDefeated ($A3), and the
  verified passwords.
- Backlog: comments for all 122 bank-4 state handlers (written from the code, with state
  numbers), kind tables and helpers; misleading auto names renamed (e.g. ObjKind01_S6_Pause,
  ObjKind01_S5_ResumePatrol, ObjKind0F_S7_BlinkWarp, ObjKind16_PathRightDown..LeftUp);
  OBJ_AUX ($08) constant; short comments for the remaining tables and secondary entries in banks
  0-3 and the fixed bank; symbolic ROM pointer operands (EffectAnimDeathBurst,
  EffectAnimBigExplosion, BossPlatformRecord, TransformFlashPalette, PaletteTarget+4);
  labelled notes for HiddenItemData, B0_UpperData and CpuVectors (.word).
- Corrections: SndChanFlags bits (0 explicit period, 1 write period high, 2 timer set by $F6,
  3 pitch envelope); Cmd_NoteLength clears bit 2; ScreenC*/ScreenD* renamed
  EndingScreen1*/EndingScreen3*.

## Examples
- `SndCmd_SetPeriod`: sets SndChanFlags bit 0, so PlayNote skips the note lookup. It then
  re-enters the channel's `jsr PlayNote` step through SndNoteEntryPtrs. $F4 and $F5 behave
  the same because the handler sets bit 0 again.
- `ObjKind04_S4_Fly`: a 9-step swoop from ObjKind04_Table that flips direction at step 5, then
  climbs right until it is above Y $50.
- `MusicHeaderPtrs` .word table resolves to MusicTrack1Header ... SilenceTrackHeader.

## Unresolved meanings (also commentary/uncertainties.md)
- Enemy identities per object kind and the contents of the cut-scene and ending pictures
  are unknown.
- The hitbox box fields and the internals of the weapon-icon records were not decoded.
- Sound bytes $8FCA-$9027 and $A590-$A5B2 were not reached by the stream walk. They may be
  unused streams.
- The format and purpose of B0_UpperData (8K bank 1) are unknown. Bank 0 is never selected.
- Whether the unreferenced fragments can be reached through some unknown indirect path is
  unresolved. They are described only by their mechanics.
- As written, kind $0F never enters its blink states 6-8. The kind-6/$12 landing timer in
  ObjKind01_S3_JumpArc can never be reached. The intent behind both is unknown.
- OBJ_AUX in kind 3 and the effect of $F6 on timing come from static reading only.

## Remaining gaps
- None in classified source. Branch labels are deliberately left as address-based locals
  (@b_XXXX), with explanations at routine level.

## Structural questions for redirect
- None blocking. Optional: S-007 natural boss defeat (reachability only). A bounded run of a
  track using $F6 (music 1, past 900 frames) would confirm SndCmd_SetTimer at runtime.
- No new toolkit issues (TK-001..TK-004 unchanged).
