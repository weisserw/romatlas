# Handoff: final editorial commentary pass

ROM classification: unchanged, 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). The map, state, ROM and toolkit were not changed.

- Checkpoint: generated/pass-003 (maps/pass-003.json, sha256 ddb848ab...), same map as the commentary baseline, so the existing commentary was continued.
- Source: [commentary/source/game.asm](../commentary/source/game.asm), sha256 5729740a..., built from commentary/tools/notes. Remaining ranges: none.
- verify: byte-identical. read: reading-after.asm refreshed. audit: passed, 2642 regions and 2806 units ([audit.json](../commentary/audit.json)).

## Changes

Lead L15: each item was checked against the code and applied. A comparison with the previous source shows only these four comments changed.

| Id | Place | Comment now says |
|---|---|---|
| E01 | ResetPpuAddress | Sets $0F00 and then 0; the $3F loaded by FlushVramQueue is replaced |
| E02 | AlignToSlope | The sign of the scroll amount is dropped; exact only for scrolling to the right |
| E03 | JumpUpdate_button_down | The short hop also follows contact with an obstacle |
| E04 | ScriptOp_GotoUnlessLeftOf | The side left of the view is not tested |

Records brought up to date: commentary/uncertainties.md, editorial-audit.md and progress.md, investigation.md and gameplay.md.
The main corrections there: PRG checksum stored 43E7, computed 98C3, while the CHR checksum matches; the keep-items code is confirmed, including the bees;
warp room eggs are in stages 37, 21 and 22, on islands 1, 3 and 5; boss relocation is still a static reading only.

## Remaining error estimate

The random samples hold 132 of 624 routines: 1 material error (0.8%, upper limit about 4%) and 6 minor ones, all corrected.
About 490 routines have had no second reader. By the sample they may hold about 4 material errors, possibly up to 20, and about 20 minor ones.

## Unresolved

Identity of ids 28, 2E and 38; song names; cause of the PRG checksum difference; use of the tables without a reader; complete natural play of the later stages.
Details: [uncertainties.md](../commentary/uncertainties.md). No question needs another round. No toolkit issues found.

## Coordinator addendum: archive format

A read-only dry run of the archive reconstruction rejected the string literals in the source. tools/build.py now writes text as hex bytes
with the characters in a comment; only those lines changed. Final source sha256 5729740a. Verify is byte-identical, the reading copy is
refreshed, the audit passed, and the reconstruction dry run gives a byte-identical ROM. Nothing was archived.
