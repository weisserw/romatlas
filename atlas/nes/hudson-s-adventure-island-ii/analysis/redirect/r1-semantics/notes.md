# Redirect r1-semantics

Input: generated/pass-001 (100% classified) and commentary/source. No proposal changes a classification or boundary.

## Files

- objects.json: all 168 object ids with name, constant, category, description, confidence, scripts, definition and stages.
  Evidence letters are the sheets in captures/ (objects_a.png and so on). Names describe the picture. Built by build_table.py.
- corrections.json: 29 corrections to names, comments and evidence texts, with locations.
- sounds.json: 27 sound names from the place of use. The sounds were not listened to.
- usage.py (static use), pics.py (object pictures), scenes.py and zoom.py (scenes). Run them from this directory.

## Method for the pictures

Load snapshot ig, patch DebugFlags $F8=1, World $D0 and StageId $D2, use the game's own fade, wait 100 frames, clear slots 4-15,
then copy the six definition bytes of the id into slot 4 and let the game run its script. This is artificial state. It shows how
an id looks with the graphics of a stage that lists it; it does not show natural reachability. Ids from $C0 up in the metasprite
table depend on the stage's sprite set, so a stage that does not use the id gives wrong pictures (seen for 16, 3D, 4B, 51, 52-55).

## Answers

1. Object identities: 133 high, 26 medium, 9 low confidence. No enemy list was found online. Wikipedia (card suits and dinosaurs,
   keys in hidden eggs) and TV Tropes (boss 2 is a large hermit crab) agree with the pictures.
2. Debug menu: no natural route exists in the code. All direct writes of $70 and $8C were listed. State 0B is stored only by the
   world select code (substate 0A), the two uncalled entries A:AA6C and A:AA75 (no operand or pointer to them in PRG), the debug
   menu itself, and two exits that test DebugReturn $FF. Its only nonzero write is B:B539 in the stage select. State 0C is stored
   only at B:B507 in the debug stage select. All 35 calls of SetState and FadeToState pass constants; INC $70 has no caller.
   Reset clears $FF. The world select input handles only A, Up and Down. The Cutting Room Floor (search summary) reaches the menu
   by changing file offset 14A68, which is the operand at A:AA58 of the world select branch. This fits.
3. PRG checksum: stored 43E7. Plain sum 99ED, without the checksum bytes 98C3. 240 variants (8 spans, 10 exclusions, sum and
   complements, both byte orders) do not match. Stopped. A later change of the PRG after the checksum was made would explain it,
   but nothing in one ROM can show this.
4. Boss 8: the second form has 64 hit points and takes ordinary axe hits while its body is drawn. Both forms were beaten with
   axe throws (32 and 64 hit points, not patched; player position, axe and invulnerability patched). Then BossState FE, FF,
   play state 0E, fade, princess scene 02/14, ending 05. See boss8-run.log and captures/sc_boss8.png.
5. Title cast, third death pose and island 8 sprite: viewed, see corrections.json.
6. Sounds: 27 names from place of use.

## Spot check

- 42 routines, seven per bank A-F, drawn with random seed 20261217 from 8 to 85 line routines: names and comments agree with the
  code. No error found.
- Targeted checks found real errors: all symbols in $8000-$9FFF used by code were compared with the bank mapped before them
  (two wrong, E:DB3F and C:A501); pictures and code against names (see corrections.json).
- Classification: 96 code runs; every run ends in RTS, RTI or JMP, or in a call of the inline table or inline object helper.
  No branch, JSR or JMP goes to a byte that is not an instruction start. The 22 routines named Uncalled or Spare that have more than one instruction were read; all
  are complete code. For the 12 data blocks without a reader a search for their address in PRG gave hits only for 2:85E2, and these
  are chance matches: three are instruction bytes of other code (bank C) and one lies inside BE_TileCollisionFlags (E:CA21). 7:8918 begins with the text ROLL. Nothing contradicts the map.

## Unsettled pictures

28, 2E and 38 (only in stage 3B), 55 (land form never created in a visited boss stage), 00 and A3-A7 (stone definition, no use).
