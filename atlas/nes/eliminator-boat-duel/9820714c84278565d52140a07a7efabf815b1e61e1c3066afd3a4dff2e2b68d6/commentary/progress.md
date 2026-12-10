# Commentary progress

Prepared verified baseline from pass-004 (maps/current.json == maps/pass-004.json), round 4.
The complete round-3 commentary is preserved unchanged at analysis/round-003/commentary/ (moved
intact before re-preparing); rounds 1-2 remain at analysis/round-001/ and analysis/round-002/.

## Round 4 final commentary / editorial acceptance (2026-12-09) - COMPLETE, audit passed

Carry-forward: tools/ and notes copied from round 3 and re-applied with tools/apply.py. Scaffold diff
vs round 3: only $C1C4-$C1C5 changed (unknown-01c1d4 Unknown -> region-1280 Data, Manual provenance).
All other 640 entries kept offset/length/kind and identical review records (only line numbers moved).
- $C1C4 note rewritten: generic data of unknown meaning, classified only by an explicit user-directed
  manual fallback, not by evidence; cli;rti decode, no reader/vector, stale-IRQ-stub vs stray bytes
  ambiguity (L-013) kept.
- Editorial fixes: undefined names in comments (TdCourseDescTable, SndTick, HudDrawBar,
  StartGameAfterFade, BvObjDepthX, DialogTextLo/Hi, BlitDest/BlitSrc); BvObjectsUpdate mechanics
  corrected; bank-1 DrydockMetasprite note now refers to DrawMetasprite; raw ROM/RAM addresses in
  comments replaced by existing labels/equates where a label exists; FixedVectorRti certainty softened.
- review.py: sub-label units summarize the shared group note; 291 Code entries that start mid-routine
  now carry a continuation unit (owner routine + local note), as the audit requires units per Code entry.
review.json: 641 entries / 860 units reviewed; editorial_audit reviewed with findings.
Verification: commentary.py audit ok (byte_identical=true, game.asm sha256 729ed2eb...);
reading copy refreshed. input/game.nes unchanged.

## Round 3 record (preserved text)

Prepared verified baseline from pass-003 (maps/current.json == maps/pass-003.json), round 3.
The complete round-2 commentary is preserved unchanged at analysis/round-002/commentary/ (diff -r
checked before re-preparing); round 1 remains at analysis/round-001/commentary/.

## Round 3 commentary pass (2026-12-09) - COMPLETE for current-source readability

Carry-forward: tools/ and notes copied from round 2, re-applied by tools/apply.py to the new
before/game.asm. Diffing round-2 vs round-3 source shows only the five expected places:
- 2:$94C3 (@unreferencedClearCarry), 2:$9A97 (@unreferencedDiscardTile), 7:$E058 and 7:$EC37
  (@unreferencedReturn): former Unknown raw bytes, now Static code. Notes rewritten as unreferenced
  code with reachability unknown, naming the twin idiom that supports the code reading.
- 7:$C1C4-$C1C5 note updated: still unknown, now cites L-013 and why it was not accepted as code.
Full inventory check unchanged from round 2: 0 auto Sub_/L_/Tbl_ names, 0 raw RAM operands outside
the RAM-clear loop, notes on every routine/data/unknown region.
review.json: 637 of 641 scaffold entries keep offset/length/kind and review credit; the four
re-classified entries (region-1276..1279) were re-reviewed with one unit each (569 units total).
review.py: fragment units added; Unknown summary updated. editorial_audit stays pending.
Verification: commentary.py verify ok, byte_identical=true (game.asm sha256 6eb09919...);
reading copy refreshed (reading-after.asm). input/game.nes unchanged.

## Earlier rounds (preserved text)

Prepared verified baseline from pass-002 (maps/current.json == maps/pass-002.json), round 2.
The complete round-1 commentary (source, tools, notes, review.json, reading copies, frozen
pass-001-final baseline) is preserved unchanged at analysis/round-001/commentary/.

## Round 2 commentary pass (2026-12-09) - COMPLETE for current-source readability

Carry-forward: commentary/tools/ (apply.py, review.py, notes/*.txt) copied from round 1 and run
against the new frozen before/game.asm. Notes are keyed by bank + CPU address, so they carry by
physical range. Diffing the round-1 and round-2 generated source showed only the expected changes:
- Provenance headers Static -> Observed for 8 regions (0:$8080, 3:$80D2, 4:$85D2, 7:$CC1C, $CDC5,
  $CF46, $D07A, $D111). Their comments were re-read: still correct; no "static-only" wording there.
- $CA7D-$CBB9 now three Data regions (CourseTimeTable 72 B, OppScriptStart 8 B, ProgressionScript
  237 B). Labels carried; notes rewritten with the proven extents (24 courses x 3 digits; record
  boundaries; 150-record parse ending at $CBBA).
- $C1C4-$C1C5 and $E058 are now Unknown (L-011). The old automatic "Generic data" boundary note
  disappeared; new honest unknown notes explain the withdrawn data claim (dummy reads, TI-007).
- Invalidated/revised records: the three new scaffold entries and the two former data entries only;
  every other scaffold entry kept identical offset/length and its review credit (638 of 641).
Redirect learning folded in: ending cutscene $0F confirmed (CDC5, D07A, IntroAfterDialog notes no
longer tentative), cheat path L-008 confirmed with natural input (TitleStartGame, IntroInput notes).
Backlog check: 0 raw RAM operands outside the RAM-clear loop, 0 auto Sub_/L_/Tbl_ names; labels
without nearby prose were reviewed and short notes added to shared entry points/tails
(LoadNametableCommon, PaletteFillCommon, Mode10Return, DelayY, CutsceneSprites, DrawResultBoatA,
ApplyPointsPenalty, TdIntegrate, TdRowRightHalf/WrapCheck/LeftHalf/Copy). Remaining unlabelled-prose
labels are table sub-labels under a shared group note, in-routine loop labels, bank entry stubs and
CHR image labels.
review.json: 641 scaffold entries reviewed, 565 units; editorial_audit pending (final acceptance).

Verification: see the round-2 handoff (commentary.py verify byte_identical=true; reading copy
refreshed).

## Round 1 record (preserved text)


## Round 1 commentary pass (2026-12-09) - COMPLETE for current-source readability

Method: source/game.asm is produced from the frozen before/game.asm by the local helper
`commentary/tools/apply.py` and the note files `commentary/tools/notes/*.txt` (equates, labels,
local branch labels, block/inline comments, operand symbols, data labels via `.org`/`.reloc`
around split `.incbin` pieces). The helper checks every immediate substitution against the
original value; ca65 verification proves byte identity. From now on, edit the notes and rerun
`python3 commentary/tools/apply.py` (it rebuilds source/game.asm from before/), or edit
source/game.asm by hand and stop using the helper; do not mix both.
`commentary/tools/review.py` refreshes review.json status/summary/source/units from the source.

Scope covered (all classified code, ~19.8 KB, 8 PRG banks):
- Bank 7 fixed: NMI/mode dispatcher, MMC1/CHR helpers, nametable RLE loader, palette fade, sprite
  emitters, HUD, opponent setup, damage roll, progression script, result/cutscene player (modes
  9/10), top-down race engine (modes 11/12: physics, AI, collisions, camera, map rows/columns,
  attributes, objects, wake), reset stub.
- Bank 0 title (5/6), bank 1 DRYDOCK (3/4), bank 2 behind-view race (1/2), bank 3 intro and course
  map (13-16), bank 4 sound driver, bank 5 data-only, bank 6 side-view start/finish (7/8).
- Every JSR target has a descriptive global label (0 auto `Sub_` names remain); every cross-scope
  branch target is named (0 `L_` names); in-routine targets use cheap locals (descriptive where
  meaningful, otherwise @loop/@skip/@return by direction).
- RAM: ~280 equates (global + bank/range-scoped aliases for reused zero-page), hardware and APU
  registers, mode/button/bank constants. Remaining raw operands: only the RAM-clear loop page bases
  (deliberate) - no other raw zero-page/absolute RAM operands.
- Data: every data region has a boundary note (manual role notes or an automatic note giving the
  range and the routines that read it); consumer-referenced entry points are labelled (no auto
  `Tbl_` names remain); small pointer tables rendered as `.word`/`.byte`.
- review.json: 639 scaffold entries set reviewed with summaries/source lines; 565 units (routines and
  tables). editorial_audit left pending (final acceptance only).

Verification: `commentary.py verify` byte_identical=true (see commentary/verification.json);
reading copy refreshed: commentary/reading-after.asm.

Deferred: final editorial audit; semantic splitting of large generic data blocks (lead L-009);
runtime confirmation of cheat path (L-008).
