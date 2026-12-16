# Commentary progress

## Round 1 commentary (2026-12-03), baseline pass-001

Prepared from maps/current.json = maps/pass-001.json (byte-identical baseline in before/).

### How the source is maintained
source/game.asm is produced by `python3 tools/apply.py` (run inside commentary/tools)
from the frozen before/game.asm plus the annotation files tools/ann*.txt (RAM
symbols, constants, routine/branch/data labels, block and end-of-line comments,
keyed by bank-qualified CPU address or physical offset). This keeps names and
comments tied to physical ranges so a later phase-1 map change can carry them
forward. Edit the annotation files, rerun apply.py, then `commentary.py verify`.
Hand edits to source/game.asm would be overwritten by apply.py.
tools/review.py refreshes review.json units/status from the generated source.

### Scope covered (all currently classified source)
- Fixed bank 15: reset/NMI/IRQ, MMC1 banking, VRAM queue and PPU helpers,
  joypad, math, RNG, shape graphics with on-demand CHR tile allocation, the
  4-object script interpreter (all 44 opcodes named), health bars, picture
  loader, text interpreter and all 16 control codes, pointer menus, campaign
  state and turn logic, monthly events, far-call stubs, sound engine.
- Banks 10-14: intro/character select, tournament/jousting, story/event texts
  and ending, raid and sword fight, siege, buy army, conquest/transfer,
  field battle; script-native callbacks labelled and explained.
- 59 inline text regions: decoded text reproduced in comments.
- Data: every table region labelled; picture CHR/screen records explained;
  composite tables split into named sub-tables where consumers give the start.
- Unknown: every unclassified range has a boundary note; five fixed-bank
  ranges have specific consumer/structure notes (see uncertainties.md).
- RAM: ~200 named variables/arrays (zero page, $0200 queue, $0300/$0400 tile
  maps, objects $0482-$0553, campaign $0554-$0686, sound $06B0-$06FE, OAM $0700).

### Counts
350 routine/entry labels, 86 data labels, 672 branch labels (573 of them
mechanical `<Routine>_Next/_Loop/_Return` names), review.json: 549 scaffold
entries, 350 units; editorial_audit pending (final acceptance only).

### Verification
`commentary.py verify`: ok=true, byte_identical=true (commentary/verification.json).
Reading copy refreshed: commentary/reading-after.asm.
