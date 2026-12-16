# Round 2 commentary handoff - FINISHED (current-source readability complete; ROM still incomplete)

## Scope / checkpoint
- Input checkpoint: pass-003 (maps/pass-003.json == maps/current.json == analysis/state.json,
  map sha256 38ea1bdfe1f6e41d028f48ec3242c47f8c4a284c064c08853f8801ea025e2604).
  ROM classification unchanged by this phase: 262156 / 262160 bytes (4 B Unknown, lead L012).
- The map had changed since round 1, so the complete round-1 commentary was preserved under
  analysis/round-1/commentary/ (verified identical copy; plus analysis/round-1/tools/ and
  analysis/round-1/scratch-cmt/) before `scripts/commentary.py prepare` created a fresh frozen
  baseline (commentary/before/, reading-before.asm, 737 scaffold entries, byte-identical).
- Names/comments were carried by physical address through the generator notes
  (analysis/tools/cmtnotes.py, round 1) and extended/corrected in analysis/tools/cmtnotes_r2.py.
- Reviewed: all 737 review.json scaffold entries (650 Code, 84 Data, 1 Image, 2 Unknown),
  1199 units; 460 entries carry round-1 credit (identical range, re-checked), 277 new/changed.
  No remaining-range list: nothing inside the current-source scope is deferred.

## Artifacts
- Editable source: commentary/source/game.asm (19407 lines); reading copy
  commentary/reading-after.asm (refreshed with `read`).
- Generator: analysis/tools/cmtbuild.py + cmtnotes.py + cmtnotes_r2.py (+ cmtparse.py);
  review inventory: analysis/tools/cmtreview.py -> commentary/review.json; working listing
  helpers: CMT_ADDR=1 cmtbuild, analysis/tools/cmtdump.py. Rebuild/compare: scratch/cmt/b.sh,
  then copy scratch/cmt/game.asm to commentary/source/game.asm.
- Records: commentary/progress.md, commentary/uncertainties.md (round 1 + round 2 sections).

## Verification
- `python3 /root/romatlas/scripts/commentary.py verify .` -> ok=true, byte_identical=true,
  source sha256 99088e8a8538bc8275cdf82a16e7dad7ae6d6eb641b3d7ed67fd331119e1550e
  (analysis/round2-commentary-verification.json). Reading copy refreshed. Final `audit` not
  run (editorial_audit stays pending for final acceptance); review.json already satisfies the
  structural audit preconditions (every entry reviewed with summary/source, every Code entry
  has units).

## Readability assessment
- Every routine entry, dispatch-table handler and data region has a descriptive name and a
  header explanation; 0 "mechanical summary" placeholders (round 1: 94) and 0 address-only
  labels (round 1: 610). All RAM, hardware, mapper and table operands are symbolic (no raw
  absolute or zero-page operands); base-1 tables are written as Table-1,y or explained in the
  region note.
- New round-2 code: all object-script handlers (256 + 54 table entries; ObjOp_XX_<Role>,
  ObjOpX_XX_<Role>) with operand
  layouts; movement-pattern commands; spawn/fire/spread/child-list machinery; off-screen
  deletion family; stage ops $E2-$FA; player sequences $84-$BC; PPU commands; arctangent
  core; player effects 1-32; shot types 2-5; debug pad-2 routine (L011).
- New round-2 data (64 L010 ranges + L011 tables): labelled tables or region notes.
- Local branch labels: 276 hand-named; 604 use the documented role scheme
  (<Routine>_Loop/Skip/Return/Exit/Entry/Join, see the file header). Inline comments 108
  (round 1: 32), concentrated on the main loop, gameplay frame, object VM/spawning, player
  ground/hit logic, sound command parser, text interpreter, title/area select.
- Weaker spots (not blocking): role-scheme labels are generic inside long routines
  (e.g. Map_DrawSplitRow, Snd_NoteMusic, DrawObj_Piece); game meaning of many opcodes,
  player states and events is mechanical/tentative.

## Findings (for redirect)
- Drop chain: enemies with ObjFlags bit 7 pick a value from weighted lists (Obj_PickDrop,
  DropListLo/Hi), spawn a type-$18 object with ObjLink = value (SpawnDrop*), and op $95 applies
  PlayerEffect[ObjLink] (power, speed, lives, invulnerability, shot boost, shake) - probably
  the power-up items. Renamed DeathEffect -> PlayerEffect, SpawnDebris -> SpawnDrop.
- Object scripts: ObjScriptHi bit 7 set = bank 3 (round-1 doc had it inverted); spawned
  bullets/spreads start in the type-$1D script with their type script as return pointer.
- PatternVectorTable ($EBC5, 16 vectors) does have a consumer: pattern command 14/16 builds
  the address with immediates at $EB51 (L010 evidence said "consumer not found").
- Probable original bugs (documented only): op $31 adds stale Temp0 ($54) to ObjYHi;
  ops $E7/$E8 read operands via (ScriptOffset),y; sound command $F8 hangs on other operands.
- Development leftovers: PPU command $16 digit ruler, $18 sound-test digits, debug routine
  Debug_Pad2Controls ($D9D9), demo input recorder in ReadJoypads_Demo, CheatInputIndex bit 7
  switches the score display to DistDigits.
- AreaVariant is the area music id (stage op $E8 restarts music with it) -> AreaMusic.

## Unresolved questions
- L005 ending (note added to analysis/leads.json): in the maiden scene check at NMI time
  NmiHandlerIndex, DemoMode and JoyPressed, and which text/button ops ($FF $17/$18/$19/$1C/
  $24/$29) the scene objects execute; exit sequences $FF $0E/$10/$11 lead to MainState $0B.
- Readers of $D2DE-$D308 and $D4C9-$D4DE (bank 14 data) not found; records in bank 13
  $AF63-$B38C between labelled tables are reached only through immediate bases.
- Game meaning of Player_StateEvent events 0-7 and of normal PlayerState values.
- L012: 4 Unknown bytes unchanged (no new evidence).

## Leads
- No new lead ids. Updated L005 (static check recipe) and L012 (attempt note).
- Toolkit: no new issues; TK-006 (generator emits raw operands / .reloc data labels) still
  applies and is still worked around by cmtbuild.py (analysis/toolkit-issues.md).

## Deferred work
- Final editorial audit (final acceptance only).
- Optional: hand names for the remaining role-scheme local labels in long routines and
  semantic names for opcodes/states as runtime evidence appears.
