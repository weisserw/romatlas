# Commentary uncertainties (round 1, carried and updated in rounds 2-6)

Interpretations below are from static reading of the code; none were re-tested at runtime
in this phase.

- Player weapons: PlayerWeapon 0 is treated as a knife (melee hit object, FindEnemyInMeleeRange);
  1/2 as two gun types. Exact in-game names unknown.
- Player state names for states 15-18, 24, 27 and 31 (diagonal/upward firing, ladder top/bottom)
  are inferred from button masks and animation sets; the $A0 (Right|Down) mask in the "diagonal"
  tests is odd and may mean something else.
- GameFlags bits: bit5 = round-select cheat, bit3 = intro already shown, bit1 = player dying /
  no-damage, bit0 = survive a hurt landing at energy 0, bit4 = walk-in. Bit0 and title sequences
  1/2 verified by redirect r2-a (L-R1-009 resolved, round 3).
- Bosses: banks 9/10/11 contain seven fixed-screen battles (BossA = bank 9, BossB..BossG) built on
  one template; letters are arbitrary. Round-2 disassembly placed them by spawn records (round
  index 0: B; 1: C, D; 2: A; 4: F; 5: G; E via GameLoopRestartSpecial). Helper names in banks 10/11
  are assigned by analogy with the bank-9 boss.
- Object fields with mode-dependent meaning (Obj_XFrac/Obj_YSpeedId/Obj_YStep/Obj_XVel...) are
  reused differently by StepObjectLinear, ApplyVelocity and the path movers; names reflect the
  main use.
- Item types (ItemType 1/2 weapons, 3 extra life, 4 bonus) come from CheckItemPickup; graphics
  not checked.
- Data banks 3, 4, 5, 8, 13 and large generic blocks: roles inferred from pointer targets
  (sound streams in bank 3, animation sets in bank 4/5, map data in banks 8/9/13); internal
  layouts not verified.
- Structural doubts from round 1 (L-C1-001..003) were resolved by pass-002 (boundary corrections
  and classification of the former unknown ranges).

## Round 2 additions
- Static-only routines with no known caller (structure clear, reachability unresolved):
  CheckPlayerOutOfEnergy, StepBlinkSequence, DemoInputRecorder, BcdSubtract, TogglePauseOnStart,
  PrimeRowBuildAtOrigin/ScheduleRowBuildDownOnce, RetreatColumnRing, Far_PaletteEditor.
  "Leftover/development" readings are tentative (lead L-C2-001). RAM $D0 role unknown (only
  incremented by PrimeRowBuildAtOrigin).
- SndCmd_Halt ($xC): mechanics settled in round 3 (leaves SoundUpdate, channel parked ~256 frames);
  no stream uses it, so its intended purpose stays unknown.
- PaletteFlashTables +48 (24 colour bytes) are not indexed by the code; purpose unknown.
- Generic data notes (bank 2 $9EE6, bank 6 $9117, bank 7 $ADD2/$AF02, bank 11 $A907, bank 12
  $86C0/$8B1C): format matches neighbours; owning record not identified.
- $F0F3/$F101 column-map pointer tables: 7-word extent inferred from sibling-table stride.
- Bank 2 $8E6E: formerly the single unknown byte (RTS opcode); no discriminating evidence. Now generic
  Data by manual fallback (L-R2-001; see Rounds 5 and 6).

## Round 3 changes
- Boss life cycle re-read from Obj_Type (DispatchByObjType uses Obj_Type-1). The round-1/2 "wreck"
  and "sink" states are the battle start (draw body into the nametable, then the movement/battle
  state). State 0 "controller script" is the defeat explosion script (records delay, dx, dy) that
  the part-destroyed code starts. Labels renamed in all seven bosses. The game meaning of each
  boss's movement scripts is still inferred, not observed frame by frame.
- Boss C's end routine does not set ProgressFlags, unlike A, B, D, E, F and G. Resolved in round 4
  (see below).
- The exit gate (ProgressFlags+0) and the round-index-3 brake trigger come from redirect r2-a
  artificial-state tests; natural play to the brake (train gaps) is not confirmed (L-R2-002).
- Unused BossX_StateTable entry 17 words ($B3BD for bosses B, C and E; $42DE for D) are probably
  table padding or leftovers; no code sets Obj_Type 18 for those bosses.

## Round 4 changes
- Resolved (L-RD3-002, redirect r3-a artificial boss kills S26-S28): boss C's battle end leaves
  ProgressFlags $05CB at 0 and scrolling resumes; boss D in the same round index 1 sets it to 1, the map
  ends at column 272 and walking off starts round index 2. Boss B sets it, the round-index-0 map ends at
  column 240 and walking off plays the helicopter scene, then round index 1. So only the last boss of a
  round opens the exit. The kills were emulated (lethal-hit injection); the walk-offs were natural.
- Pass-004 promoted 38 code regions (2325 B) from Static to Observed using artificial-state traces only;
  natural-play reachability of those paths is still not established.

## Round 5 changes
- Bank 2 $8E6E: lead L-RD4-001 (classify as a duplicate-RTS Static Code byte) was rejected by
  independent review. In the ROM's four other RTS-RTS pairs a branch targets the second RTS; here
  the only nearby branch (BNE $8E5F) and the fall-through end at the first RTS ($8E6D), so the
  idiom gives no support. With no reference, consumer or observed fetch, code versus leftover
  non-code byte stays ambiguous (evidence-policy.md:77). It remained unknown in round 5; reopen only on new
  evidence (observed fetch at physical 20094, a real consumer, or control-flow structure).
  Source: analysis/round-5/rtspair-branch.out, analysis/handoffs/round-005-disassembly.md.

## Round 6 changes
- Bank 2 $8E6E (physical 20094): pass-006 classifies the byte as a 1-byte generic Data region with
  provenance Manual, by a user-authorized batch fallback (analysis/handoffs/round-006-disassembly.md).
  This is not evidence: no new observation or static proof was gathered, and code versus data remains
  evidentially unresolved. L-R2-001 is closed by the fallback, not answered. The source emits the byte
  as data with a neutral note and no label; no game meaning is assigned. The map now has 0 unknown
  bytes; 262159 bytes are evidence-backed and 1 byte is this manual fallback.
