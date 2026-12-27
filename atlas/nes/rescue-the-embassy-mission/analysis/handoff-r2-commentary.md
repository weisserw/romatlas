# Handoff: round 2, commentary

Status: finished for all currently classified source. The final editorial audit is still pending by design.

## Checkpoint
- Input map: maps/current.json = maps/pass-002.json, SHA-256 85acbef2647bdfbdd4cede768cc94dae4e339a5bf481717b80519607ae4917ec. Maps, state and ROM are unchanged.
- Commented source: commentary/source/game.asm. Reading copy: commentary/reading-after.asm. Tables that produce it: tools/commentary/ (in sync).
- Round 1 is preserved in analysis/round-1/commentary/ and analysis/round-1/tools-commentary/.

## Scope
- Regions reviewed: 2101 of 2101 (2100 classified, 1 unknown byte with its note).
- Units: 640 of 640, one for each code region. Round 1 had 198 more units for parts of data regions; 188 are now regions, and ten second names were removed (below).

| Group | Regions |
| --- | --- |
| Same range and same text as round 1 | 1789 |
| Same range, text changed | 105 |
| New range (9,239 bytes, all data) | 207 |

- Carried over: names, comments and review credit of the 1894 unchanged ranges.
- Reviewed again: the 207 new ranges (decoded values, record sizes and end marks), all 58 routines of 40 or more instructions, and about 80 shorter routines. Other routines were not read again; they keep their round 1 review.
- Nothing was lost by accident: every round 1 name was compared by address. Exact ranges: analysis/r2/commentary-carryover.json.

## Verification
- Fresh rebuild byte identical (commentary/verification.json, game.asm ff12402f...7441).
- Naming check (naming_issue in scripts/commentary.py): no address-like names. The final `audit` command was not run.

## Names removed or changed
- Removed second names, now base + offset: LogoFadeInColorsThird, LogoFadeOutColorsThird, IntroManPathDurations, DoorwayColorsThird, RopeStageEnds, MissionTimeSeconds, SearchlightOrderThird, FacadeMetatiles_Last, SearchlightPath_1_End, SearchlightPath_4_End.
- SearchlightSet_1 and _2 exchanged, so the number is the rank.
- RopeStageStarts is RopeStageBounds; PacketLength0 is PacketBytesQueued; IntroHold is VanFrontPicture.

## New notes
129 short notes in 51 routines; 43 of these had none. Of the 58 routines of 40 or more instructions, 54 now have notes. The other four read clearly: ApplyPicturePalettes, StepEnemyCell (same as StepForward), DrawBrokenWindow and CommandMapScreen. The format notes at the start of the room view, enemy picture and pulse instrument series were extended.

## Corrections to round 1
| Place | Was | Is |
| --- | --- | --- |
| 7:$C335, $C3D4 | operands named StreetMap (bank 0) | ObjectTilePointers and ObjectPalettes (bank 2, mapped at $C2DA) |
| 7:$EE56, $F113 | packets start with a total length and end with zero | address, tile count, tiles; one byte count covers the buffer |
| 5:$924A | gaps between rope stages hide a rescuer | the stages join without gaps |
| 7:$ED15, 4:$8D67 | four searchlights are drawn in turn | only the first three records are ever drawn |
| 6:$9168 | shots a rescuer survives | the shot that loses him: 4, 4, 3, 2, 2 |
| 6:$9D22 | bias keeps enemies from moving alike | a number added to facing and a random byte; two bits used |
| 6:$92F7, 7:$D4FF | not selected on the known path | not reached: ControlStyle is always 1 |
| 7:$EF39, $EF5E, $F3C1, $F3CF | round 1 handoff called them possibly dead | live; users named, only the skipped instructions are dead |
| 7:$D535, $D5BD | rectangle size shown as sprite position | RectWidth, RectHeight, PaletteNumber |

Table addresses built from two constants (for example FacadeMap, IntroCarPath, MapWalkPath) now use the table's name.

## Structural questions, most useful first
1. Bank context in the map. All 283 bank 7 code regions carry prg_banks [0,1,14,15], but $C2D6 and $C3C8 run with bank 2 at $8000, UnpackRoomView with bank 1 and the sound driver with bank 3. Test: derive the bank from the constant passed to PushSelectBank ($C2DA loads 2), or log the mapped bank at $C335, $C3D4 and $C2BE in an existing interior replay. Kinds do not change.
2. Can four searchlights be visible at once? The fourth can hit the sniper but is not drawn. Test: watch $73 for a value above 3 during the natural street replays.
3. 7:$DD24 compares with a leftover value in $64. Test: watch the exit path in a scope run with a window at the left edge. This affects behavior only, not classification.

## Remaining
- Commentary ranges: none for the current map.
- Meanings still open: commentary/uncertainties.md. File 0x1C2E5 stays unknown.
- No toolkit defects were found in this phase.
