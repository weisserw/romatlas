# Round 2 — commentary handoff

Status: **COMPLETE** for current-source readability at checkpoint pass-002 (whole-ROM
classification still has 1 unknown byte; final editorial audit deliberately not run).

- Input checkpoint: **pass-002** (maps/current.json == pass-002 == analysis/state.json; the old
  commentary baseline was pass-001, so the map had changed).
- Prior commentary preserved: the entire round-1 commentary/ directory was copied (diff-checked
  identical) to [analysis/round-1/commentary/](../round-1/commentary/) with its tools in
  [analysis/round-1/tools/](../round-1/tools/), then a fresh baseline was prepared with
  `commentary.py prepare` (807 scaffold regions, byte-identical).
- Source: [commentary/source/game.asm](../../commentary/source/game.asm) generated from
  [commentary/before/game.asm](../../commentary/before/game.asm) + [commentary/notes.txt](../../commentary/notes.txt)
  by `tools/cmt.py build`; review via `tools/cmt_review.py`. Only change to tools/cmt.py: the
  banner says pass-002.

## Carried vs new
- Carried: all round-1 notes (routine/RAM/data names, 756+ branch labels, block comments) by
  bank:CPU = physical identity. Rebuilt unchanged against pass-002 → byte-identical before edits;
  every op/lbl/blk/cmt key checked to land on an instruction, every region/unk key on a region start.
- Invalidated: 15 consumed gap notes (replaced by real labels), stale "unclassified" prose in 4
  headers, PitObjectHandlers/AttractScript boundaries, round-1 guesses contradicted by the new code
  (PitJackOffsetX/Y → PitDirStepX/Y, PitAdjustObject3 → PitPositionMechanicItem,
  PitStartObjectAction → PitStartReturnWalk, PitHandlerB7DF → label `wrench_done`, pit RAM aliases
  PitObjAux/Aux2/Flags → PitObjDir/Counter/WheelState/Param/Route + PitSpareTyreLevel, wheel-sprite
  bit comment).
- New: bank 7 crew logic (28 routines incl. 13 state handlers, e.g. `PitStateCarryJack`,
  `PitStateJackUp`, `PitStateWrench`, `PitStateWheelChange`, `PitStateTyreFit`, `PitStateRefuel`,
  `PitStateEngineWork`, `PitCrewAction`, `PitWalkStep`, `PitCollideObject`), 105 branch labels,
  block comments, 13 data structures; bank 10 `SecretIrqSplit`, 5 attract steps / helper,
  `SecretPagePalettes`, `AttractCaptionText`, `TitleEngineSample`; bank 12 `EmptyActorShape`;
  bank 15 $F3A9 generic-data note.

## Verification
- `commentary.py verify` → **byte_identical=true** (fresh, after final rebuild);
  `commentary.py read` refreshed reading-after.asm.
- review.json: 807/807 entries and 641/641 units reviewed; editorial_audit pending.
- 436 routines named (0 placeholders), 0 raw RAM / absolute ROM operands, no bare `@skip`.

## Readability assessment
Whole classified source meets the round-1 standard; the pit module is now readable end to end
(state machine documented at PitObjectHandlers and in each handler header). The deepest remaining
weakness is the automatic return-walk route logic (labels + mechanical comments, intent tentative).

## Unresolved meanings
- Crew roles (jacks 9/10, wheels 5-8, mechanic 3, fuel man 4, object 11 item) from manual + code,
  not traced per action; AttractCaptionText wording not decoded; sample sounds inferred from use.
- 15:$F3A9-$F3BA purpose unknown; MapBankA000Direct (7:$BFB8) and MapBankA000Direct10 (10:$B81E)
  have no caller.

## Remaining gaps
- None in current-source readability. Unknown byte 7:$B912 (physical 63778, 1 B) carries an
  explanatory note (L-009 blocked). Final editorial audit reserved for archive acceptance.
- Toolkit: no issues found.
