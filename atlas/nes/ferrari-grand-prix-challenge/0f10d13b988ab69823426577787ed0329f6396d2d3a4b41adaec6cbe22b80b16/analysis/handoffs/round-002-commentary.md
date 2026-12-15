# Round 2 commentary handoff

Status: **complete** for the current-source readability scope. This is not final editorial
acceptance (editorial_audit stays pending). Whole-ROM classification is a separate matter:
3 bytes remain unknown (L-016).

## Checkpoint and preservation
- Baseline: pass-002. maps/pass-002.json, maps/current.json and analysis/state.json are equal
  (sha256 8516c2a3...). Classification is unchanged: 100.00% (262157 / 262160).
- The map had changed since round 1, so the complete round-1 commentary was copied first to
  analysis/round-1/commentary/ (checked identical with `diff -r`, README added). The original
  directory was moved to scratch/commentary-round1-moved/; it was not deleted. Then
  `commentary.py prepare` built the fresh baseline: commentary/before/, baseline.json,
  reading-before.asm and an 889-entry review scaffold.
- Carry-over: commentary/notes/*.txt and commentary/tools/annotate.py came from round 1.
  - Notes are keyed by physical bank:cpu, so every name and comment landed on the same bytes.
    The new tools/check_notes.py found no orphaned key.
  - Records that the new classification affected were revised: stale "unclassified" wording,
    tables that are now classified, and labels split by new data regions (AD63, E49C, FE88,
    B608).
  - Unaffected round-1 prose was kept.

## Verification
- `commentary.py verify`: ok true, byte_identical true (commentary/verification.json).
- Reading copy refreshed with `commentary.py read` (commentary/reading-after.asm).
- Instructions are never re-encoded. The new `.word`/`.byte` pointer tables and the `O`
  operand aliases are covered by the same byte-identical rebuild.

## Scope covered
- All 522 code regions (30,711 bytes), 332 data regions, 32 CHR units and 3 unknown bytes.
- review.json: 889 scaffold entries are status=reviewed, each with a summary and source
  location. There are 872 units: routine units, plus new data units for labelled tables.
- New code (L-010, 2,568 B): frame handlers for states 4, 5, 7, 9, 11, 13, 14, 17-20, 22 and 24.
  Each has a block comment, named section labels and new RAM names (Grid*, PitStop*, ...).
- L-012 sound block (bank 15, $FC88-$FE2C): SoundFx0-7 writers, PitStopEngineIdle, the sound
  trampolines and their copies. SoundBank6Trampoline calls an RTS, so it does nothing.
- L-017 fragments with no caller:
  - Fragments inside a routine (C3E4, F4F6, F9BB, F243, AB56, 9147, 9FB4) get no label of
    their own (new `N` directive) and an explanation.
  - Standalone fragments are named (PrintHexByte, DrawSceneryRows21_Unused, PitSeqSquareTone,
    SoundFxDispatch).
- Data:
  - Every data block has a role/format note by lead (L-001 stale image, L-005 screen content,
    L-011 smooth tables, L-013 filler, L-014 code-read tables, L-015 tile streams). An automatic
    "Read by" line lists the consumers with exact operands.
  - Pointer tables are written as label lists: NmiStateTable, NmiMenuHandlerTable,
    NmiMenuBankTable, SoundDriverCallVectors, BgPatchFrameTable, SteerSignPatchTable,
    SoundFxJumpTable and EngineSoundParamTable.
  - 54 tables inside generic blocks got labels where a reader fixes their start, e.g.
    RoundRecordTimes, TrackLength_Lo/Hi, StateMusicTable, DriverNames, TeamNames,
    DriverCountryCodes, DigitTilesTop/Bottom and ChampionScreenStream.
- Backlog fixes in round-1 material:
  - 41 text tables were renamed after their text, e.g. LappedText and EnterNameText.
  - The state constants and build handlers for screens 5, 9, 11 and 17-20 now have
    descriptive names.
  - The DrawSceneryRows comment was wrong and has been corrected: the routine copies nothing
    in this build.
  - DebugCursorX/Y replace Var_004F/0050.
  - The comment paragraphs were reflowed.
- Counts: 372 global code labels (542 including data labels), 1,263 local labels, 328 RAM
  symbols, 47 constants, about 21,000 source lines.

## Readability assessment
- Good at routine level everywhere. The new handlers explain purpose, state flow, timing splits
  and RAM roles.
- Uneven in some places:
  - Inside the long pit-stop and grid-list handlers, branch-level comments cover the main
    phases only.
  - Some RAM keeps address names (RoundVar006B, Var_063F and a few round-1 Var_xxxx), and
    some State21/State09 operands are raw ($03AC-$03AE, $0214-$0217).
  - Generic data blocks have role notes only.

## Examples (commentary/source/game.asm)
- `State04_Frame`: the scrolling qualifying grid list, with row building, the sprite-0 split
  and the exit rules.
- `State07_Frame`: the pit stop. A and B alternate, the clock runs at one tenth per 6 frames,
  and the player loses a position for each second after 4 s.
- `NmiMenuHandlerTable` / `NmiMenuBankTable`: the full menu dispatch, rendered as labels.
- `State22_Retired` and the RaceEndReason notes.
- `ZeroPageCodeImage`: the note on the code that runs from RAM.

## Interpretation changes (useful for redirect)
1. **Screens.** Texts read by the new code identify these states:
   - 5 = Grand Prix result
   - 9 = "F1 DRIVERS CHAMPIONSHIP"
   - 11 = demo intro (a car drives in, then the demo race starts)
   - 17 = "CONSTRUCTORS CHAMPIONSHIP"
   - 18 = "CONGRATULATIONS YOU ARE THE NEW CHAMPION"
   - 19 = START continues, SELECT saves
   - 20 = restart code shown
   - 24 = "YOU FAILED TO QUALIFY"

   Championship flow: 14 -> 5 -> 9 -> 17 -> 19 (-> 20) -> 2. After round 16 the flow goes
   17 -> 18 (if the player is first, driver $15) or -> 15.
2. **Race-end reasons.** RaceEndReason 2 = OVER POSITION LIMIT, so EliminationPos is a
   position limit. 3 = YOU WERE LAPPED: the leading car passes the player, or the player is
   lapped during a pit stop. 4 = YOU CRASHED.
3. **ChampData384.** Its records start with a driver id ($15 = player), followed by digit
   fields that are probably points.

## Unresolved meanings
See commentary/uncertainties.md. In short:
- the ChampData384/3C0 layout;
- what the state-14 result animation depicts;
- the pit-stop sprite reading (crew, tyres, car);
- state 15;
- where the race scenery rows are drawn, given that DrawSceneryRows copies nothing;
- the extents of some labelled tables that run past their region;
- L-017 fragments, which are unreachable statically only (no runtime proof).

## Structural questions for redirect (evidence-policy: suggestions only)
- **L-017.** The fragments are coherent code with no static caller. A bounded trace check
  (any opcode fetch at $C3E4, $F243, $FCC0-$FDF4, $E920) would confirm that they never run;
  classification would not change.
- **L-016.** The 3 bytes are unchanged. $8095 and $C095 sit at the reset-stub tail; $86DC
  follows a JMP in the sound driver.
- **Tables that run past their region.** PitCrewStepY ($A80D, indexed by step*4 up to $FF)
  and PitCrewStepAttrs ($AA1D) are read past the end of their data region. That is
  consistent with generic data, but the region boundaries are not table boundaries.

## Remaining gaps
None in the current-source readability scope. Not done (outside this phase): the final
editorial audit and the 3 unknown bytes.

## Artifacts
- Source: commentary/source/game.asm, built from commentary/notes/*.txt and
  notes/HEADER.asm by `python3 commentary/tools/annotate.py review` (build plus review.json).
  Edit the notes, not the source.
- Helpers: tools/check_notes.py, tools/datarefs.py, tools/ramgaps.py.
- Records: commentary/progress.md, commentary/uncertainties.md, commentary/review.json,
  commentary/verification.json and commentary/reading-after.asm.
- Round-1 copy: analysis/round-1/commentary/.
- Toolkit: no new issues (analysis/toolkit-issues.md is unchanged).
