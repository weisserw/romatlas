# Gameplay research

## Identification (local, confirmed in emulator)
- Title screen: "ELEVATOR ACTION", "(c) TAITO CORP. MCMLXXXV, LICENSED BY NINTENDO OF AMERICA INC."
  NES/NROM (mapper 0), 32 KiB PRG + 8 KiB CHR, SHA-256 b72c924b...576c.
- No external manuals/walkthroughs were consulted in round 1 (not needed for the easy gains; all
  statements below are local observations or code reading, marked as such).

## Controls and flow (observed)
- Title menu: 1 PLAYER / 2 PLAYERS cursor (Select moves cursor), Start begins: "PLAYER 1 READY",
  then the agent slides down a rope onto the roof and starts in the roof elevator at floor 30.
- Idle at the title starts an attract demo (AI play from floor 24 downward).
- IMPORTANT: emulator.input must be sent as {port:1, buttons:[...]} (TI-006); early round-1 runs that
  used button/pressed were demo-only.
- Start during play shows "PAUSE" (task suspend $82B8 / resume $82D4).
- In-game (expected NES mapping, only partly confirmed): Up/Down drive the elevator, Left/Right walk,
  B shoots, A jumps. Shooting and shot-out lights were seen in the attract demo; per-button effects in
  real play were not individually verified in round 1.
- Red doors hold documents (arcade convention; not confirmed locally).

## RAM contract (code reading + bounded patches; artificial-state notes)
- $0580: $FF during the attract demo (path $BB65 sets $058F=7); 0 in a real game. With $0580=0,
  $0301=1 (2 PLAYERS selected, set at $9E09) selects the 2-player alternation path at $BBBE.
- $058E: building/level number (0-based). Incremented at $C0C1 on level clear; displayed +1 by $F589.
- $058F: floor progression counter; real game sets 0 ($BB5C), demo sets 7 ($BB74), before `jsr $BE56` (play-a-life routine).
  Patch recipe: run_until PC=$BE56 after Start (real game: traces/round1/snapshots/real_be56_f1b.json already has $058F=$1B written), write $058F=$16 (lower floors
  11-7) or $1B (floors 5..B1 with the getaway car). $058F>=$1D with $0692=0 arms the bottom sequence ($C010).
- $0590: lives/credit counter used by the 2-player loop ($BBFF-$BC98).
- $0691: level-clear flag; nonzero makes the per-frame check at $C047 branch to $C0BE (inc $058E,
  rebuild). Writing $0691=1 at floor 1B produced the level-2 purple building (floors 30..28).
- $0300/$96/$98: controller state (ReadJoypads $81DD stores to $96,x/$97,x).

## Milestones (see analysis/scenarios.json for exact routes)
- Visited: title, attract demo, real 1P start (rope intro), pause, 2P start, demo at floors 11-7 and
  5-B1 with the car (patch), demo player loss -> title, level-clear transition to building 2 (patch $0691,
  demo and real), real play from floor 6 (patch $058F=$1B) including a shaft fall.
- Not reached: natural getaway-car level clear, document-collection effects, later buildings beyond 2,
  any ending (arcade original loops; no ending confirmed for this port).
