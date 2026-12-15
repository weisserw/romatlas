# Round 1 commentary handoff

Status: **complete** for the current-source readability scope. This is not whole-ROM
classification and not final editorial acceptance (editorial_audit stays pending).

- Baseline: pass-001c (maps/pass-001c.json = maps/current.json = analysis/state.json,
  sha256 8136d16b...). Classification is unchanged: 63.49% (166,440 / 262,160 bytes
  classified; 95,720 unknown, all PRG).
- Prepared with `python3 /root/romatlas/scripts/commentary.py prepare <workspace>`.
- Verification: `commentary.py verify` gives ok true, byte_identical true
  (commentary/verification.json). Reading copy refreshed (`commentary.py read`):
  commentary/reading-after.asm.

## Covered scope
- All 451 classified code regions (27,610 bytes) in all 16K banks, all 159 data regions,
  32 CHR units and all 172 unclassified ranges.
- 417 global labels, every one descriptive (no address-only `Sub_`/`Entry_` names left). The
  321 routine units have block comments covering purpose, inputs/outputs, state changes and
  bank context. Named section labels mark the control flow of the large race routines
  (UpdatePlayerEvents, UpdateOpponents, UpdateDriving, ResetRaceState, NmiRaceFrame).
  The remaining 1,139 local branch labels are derived from the branch condition
  (`@PauseFlag_zero`, `@Joy1Held_has_BTN_LEFT`), or named `@loop`, `@join`, `@long_branch`
  or `@return`.
- 335 RAM symbols with array sizes, plus bank-specific aliases where menus reuse race RAM.
  Also hardware and MMC1 port names and 45 constants: STATE_*, BTN_*, PRG_BANK* and SND_*.
- Data: the header, vector tables and GameStateHandlerTable are rendered as
  `.byte`/`.word` with labels. The 55 counted tables have role labels. Every unclassified
  range has a note giving its physical range, bank and CPU window, any open lead, and the
  routines that read it.
- review.json: all 814 scaffold entries are status=reviewed with summaries and source
  locations; 321 units.

## Readability assessment
Routine level: good. Every routine says what it does and which banks and RAM it uses.
Inside routines the depth varies:
- Race core, NMI, main loop and menu flow: detailed.
- Sound-effect engine (bank 13) and the build handlers of unidentified screens (5, 9, 11,
  17-20): mechanical comments only.
- Sound-effect work bytes $07A2-$07DF and some channel arrays: address-based names.
- About 13 race variables keep `Var_xxxx` names. Most are set at race setup and never read
  in classified code.

## Examples (commentary/source/game.asm)
- `MainLoop`, `NmiHandler`, `NmiRaceFrame`, `ApplyStateChange`: the screen/NMI architecture.
- `UpdateDriving`: race end and qualifying end transitions, steering, gears, acceleration.
- `UpdateScrollAndProgress` / `AdvancePlayerDistance`: lap counting.
- `SoundDriverCall` / `SoundTick` / `SndPatternListCommand`: the sound driver interface and
  the pattern format.

## Findings useful for redirect
1. **L-002 (race finish).** In championship races, completing the 6th lap sets
   RaceEndReason ($72) = 1 and RaceEndParam ($73) = RacePosition ($FA91-$FA9F). Input is
   then cleared, and when PlayerSpeed reaches 0 the game goes to state 14 (race result).
   RaceEndReason 2-4 go to state 22 (retired). Practice ends when PlayerLap ($06C8) equals
   PracticeLaps ($071A), then goes to state 13.
   Qualifying is one lap with RaceSession ($5F) = 0. When the car stops it goes to state 4,
   or to state 24 if LastLapTime ($05E4) is slower than QualifyTime ($0568).
   Bounded test: from a race snapshot, set $06C8=5 and drive over the lap line (or set
   $52/$53 just below the track length $E3BA/$E3CA[TrackIndex]), then trace states 14 and 5.
2. **L-003 (restart code).** State 21 is the code entry. State21_Decode ($A365, bank 7) maps
   characters through $A48F/$A4C8 into CodeBuf ($0200), sets AutoTransmission and
   ChampionshipMode, and goes to state 5. State21_PrintCode ($A406) builds a code from
   RoundIndex and the championship data. Both are good targets for decoding the
   password format.
3. **L-004 (indirect jumps).** The pointer tables are known exactly:
   - NmiStateTable $C20F (25 words) and NmiMenuHandlerTable $C4D9 (25 words, banks from
     $C50B). Several menu frame handlers (states 4, 5, 7, 9, 11, 13, 14, 17-20, 22, 24) lie
     in unclassified bytes.
   - The bank-3 frame tables $AD84 ($70 words) and $AE54 ($24 words).
   - SoundDriverCall vectors $810D/$8113 (6 entries).
   These tables can be classified as data and their targets taken as code roots.
4. **L-005/L-006.** The unclassified-range notes list the consumers of each table.
   Examples: bank 0 $8142/$A1A0 steering/curve tables (BuildRoadOffsets);
   $8710/$9390/$9B10 edge tables (RoadObjectX); bank 3 $A770-$A9C5 status-bar graphics
   and column-address table; per-round tables $C92B/$C96D/$C9AF/$C9F4; track length tables
   $E3BA/$E3CA; and $EF9E, a row/depth table used everywhere.
5. Screens 5, 9, 11 and 17-20 are unidentified. Reaching them (e.g. state 5 after a
   restart code) would let them be named.

## Unresolved meanings / structural questions
See commentary/uncertainties.md. In short:
- the pit-lane reading of PitState and the trackside sequence;
- RaceEndReason 2-4;
- EliminationPos;
- state 24, which may be "not qualified";
- the sound-effect variables;
- what the roadside, lane and event objects depict.

## Remaining gaps
None in the classified-source readability scope. Not done (outside this phase): final
editorial audit, and the 95,720 unclassified bytes, which keep honest raw-range notes.

## Artifacts
- Source: commentary/source/game.asm (buildable; local only). Reading copy:
  commentary/reading-after.asm. Frozen baseline: commentary/before/,
  commentary/reading-before.asm.
- Notes that drive the source: commentary/notes/*.txt and commentary/notes/HEADER.asm.
  Builder: commentary/tools/annotate.py (`review` = build + review.json;
  `list`/`summary` = reading aids). Rebuilding overwrites source/game.asm, so edit the
  notes, not the source.
- commentary/review.json, commentary/progress.md, commentary/uncertainties.md,
  commentary/verification.json.
- Toolkit: no new toolkit issues found in this phase (analysis/toolkit-issues.md is
  unchanged: TK-001 to TK-005).
