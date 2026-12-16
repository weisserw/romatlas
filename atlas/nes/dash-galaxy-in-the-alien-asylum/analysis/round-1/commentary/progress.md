# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 commentary (checkpoint pass-001, 2026-12-01)

Scope: the whole current source (525 phase-1 regions; 531 review entries incl. 6 unknown
ranges). Status: current-source readability pass complete; final editorial audit pending.

Method: commentary/source/game.asm is rebuilt deterministically from the frozen
commentary/before/game.asm plus annotation files workspace tools/cmt/ann/*.txt by
tools/cmt/gen.py (labels, branch names, RAM/hardware/constant symbols, block and inline
comments, data label splits; exact bytes preserved). tools/cmt/review.py refreshes
review.json. To continue: edit ann/*.txt, run `python3 tools/cmt/gen.py`, then
`python3 /root/romatlas/scripts/commentary.py verify .` and `read .`.

Results:
- 460 global labels (every jsr target and every code-region entry named; no Sub_/region_
  names left), 672 local branch labels (descriptive where meaningful; ~85 mechanical
  @loop/@skip/@return), ~200 RAM/hardware symbols and button/pickup/joypad constants;
  no raw RAM operands remain except page bases in the reset RAM clear.
- Headers for all routines and data tables; inline comments in long routines.
- Major systems explained: sound driver, NMI/hooks, status split, VRAM queue, text,
  attract demo, title/level select/intro, floor phase (tiles, push blocks, doors,
  elevator, bombs/detonators), room phase (player state machine, pickups, enemies and
  generators, camera, room scripts read from CHR ROM), object animation engine,
  metasprite drawing, scripts (34 opcodes), fades, scoring.
- review.json: all 531 entries reviewed with summaries/source locations, 646 units;
  editorial_audit left pending (final acceptance only).
- Verification: commentary.py verify -> byte_identical true (commentary/verification.json);
  reading-after.asm refreshed.

Unresolved: see uncertainties.md.
