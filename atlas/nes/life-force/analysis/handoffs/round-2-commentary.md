# Round 2 commentary handoff

**Scope:** the whole source on the pass-002 baseline. Remaining ranges: none.

**Verification:** toolkit commentary verify gives byte_identical true. The reading copy is refreshed. Baseline map, state and manifest hashes agree with the checkpoint. The final audit was not run; editorial_audit is pending.

**Kept:** round 1 commentary, whole, in analysis/round-1/commentary (hashes in analysis/round-1/commentary-files.sha256).

**Review:** 1283 of 1283 entries, 1410 units. 1080 units unchanged since round 1; 330 changed and read again.

**Changed**
- Redirect corrections applied, except the `rts` rewrite, which disassembly rejected. LoneRts5 and LoneRts7 now state what is known.
- Type $51 is called `CapsuleSpot...`, not `HiddenCapsule...`: that name already belongs to type $1C in bank 5.
- Many bare numbers became constants, among them about 85 sprite ids. Sprite ids from $40 on depend on the stage; constants.inc says so.
- Short mechanism comments added in long routines. game.asm says that enemy and boss names are ours.

**Mistakes of round 1 corrected**
- UsePowerMeter: button A, not B.
- LoadStage: $0100-$01C9 is the palette buffer, trails, missile fields and ObjLeader, not object slots.
- FireWeapons: ripples get two shot slots, like normal shots.
- Status bar in a one-player game: player 2's line is cut to four tiles, not blank.
- Ending beam: the names of the left and right queue routines were exchanged.
- PlaceLaser used the name of another scratch variable; parts of UpdateShot and UpdateMissile were named after neighbouring routines.
- Pointer tables for shooter positions and trails now use RAM names, so they follow if RAM is moved.

**Unresolved meanings:** see commentary/uncertainties.md. All are questions of intent.

**Questions for redirect:** none that block. Optional: 7:C3C3 tests player 1's missile level for either player when it sets the enemies' extra hit points. A two-player run could confirm the effect.
