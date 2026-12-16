# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 commentary (2026-12-14), baseline pass-002

Preservation: the complete round-1 commentary/ was copied to analysis/round-1/commentary/
(verified identical with diff -r) before `commentary.py prepare` made a fresh baseline from
pass-002 (maps/current.json = analysis/state.json = maps/pass-002.json, sha256 8516c2a3...).
The moved original is also kept at scratch/commentary-round1-moved/ (not deleted).

Carry-over: commentary/notes and commentary/tools/annotate.py were copied from round 1.  The
notes are keyed by bank:cpu (physical), so every round-1 name/comment landed on the same
bytes; tools/check_notes.py confirmed no orphaned key.  Stale "unclassified" wording was
rewritten for the newly classified tables.

Builder changes (tools/annotate.py): `N` directive for unreferenced fragments inside routines;
role/format notes for every data block by lead (L-001/L-005/L-011/L-013/L-014/L-015/L-010)
plus an automatic "Read by" consumer list; pointer tables rendered as .word/.byte label lists
(NmiStateTable, NmiMenuHandlerTable, NmiMenuBankTable, SoundDriverCallVectors,
BgPatchFrameTable, SteerSignPatchTable, SoundFxJumpTable, EngineSoundParamTable); paragraph
reflow of block comments; L-016 notes for the 3 unknown bytes; review.json data units for
labelled tables.  New helpers: tools/check_notes.py, tools/datarefs.py, tools/ramgaps.py.

New notes: notes/05-round2-handlers.txt (frame handlers of states 4, 5, 7, 9, 11, 13, 14, 17-20,
22, 24 and their data), notes/06-round2-fixed.txt (L-012 sound block, L-017 fragments, fixed-bank
tables, bank-3 tables, race-end reasons).

Names/interpretations changed: STATE_05/09/11/17/18/19/20 -> STATE_GP_RESULT,
STATE_DRIVERS_TABLE, STATE_DEMO_INTRO, STATE_CONSTRUCTORS_TABLE, STATE_CHAMPION,
STATE_CONTINUE_OR_SAVE, STATE_SHOW_RESTART_CODE (build handlers renamed accordingly);
RaceEndReason 2/3/4 and EliminationPos confirmed by the state-22 texts; Temp05/QualVar61/
QualVar2D8/MenuVar5E -> Grid* names; PitStopVars -> PitStopTime; Var_004F/0050 ->
DebugCursorX/Y; 41 text tables renamed from StateNNTiles_xxxx to their text; DrawSceneryRows
comment corrected (it copies nothing in this build).

Scope covered: all 522 code regions (30,711 bytes), 332 data regions, 32 CHR units and 3 unknown
bytes.  review.json: 889 scaffold entries reviewed with summaries/source, 872 units.
editorial_audit stays pending (final acceptance only).

Verification: `commentary.py verify` ok, byte_identical true; reading copy refreshed with
`commentary.py read`.
