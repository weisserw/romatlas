# Final acceptance

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
The final editorial audit is recorded and all toolkit checks pass. Only comments and one constant name changed; ROM, map, state and toolkit are untouched.

## Hashes (sha256)
| File | Hash |
|---|---|
| input/game.nes | 6d9958dc0d3b72baa852d6fcd74fcba94e6e8b1ebdd00ef9c0437fa9da0a3ab3 (unchanged) |
| maps/current.json = maps/pass-003.json = analysis/state.json | 63ef7c860d64e64c32ecf7e8d1786295d8072e3659328a34aea84a52114dc785 (unchanged) |
| commentary/source/game.asm | 388de7d969ba91d25ca48067f093526eb1d63ebc718a7c90e61a076cbb5a2877 (was 318347fd...f318) |
| commentary/reading-after.asm | 0e1e96064cd8f735c19a92e790cc3bf24c7d6285b01b1694b0af6472436a44cb |
| commentary/review.json | 3f07da950c678612a430d9c8a829b1f6ac8701c926b3bde2478a278eea48ca48 |

## Toolkit results
- `commentary.py verify`: ok, byte-identical
- `commentary.py read`: ok
- `commentary.py audit`: ok, 923 regions, 564 units, editorial_audit true
- All 384 code regions are covered by reviewed units.

## Corrections
- Applied: the 7 corrections and 4 sound descriptions of r2-redirect.md. The water beast text also says that it needs water ahead to land in.
- Same interval error found elsewhere and fixed: sea cannon 77 frames, king's orb 121, tree monster 80/108/228, cymbal monkey 17/33/49, and two status bar split comments.
- Other factual fixes: the blinking item is the key, not the extra life (constant now ANIM_KEY_BLINK); the water beast is green, not purple; the crab's surface flag; the cloud movement in the airship scene; barHiddenLines.
- About a dozen notes moved to the instruction they describe.

## Spot check
92 random comments from all 13 code banks: 6 needed a fix (6.5%), of which 3 were wrong or imprecise (3.3%) and 3 misplaced.
Widened to all 917 comments inside routines (read beside a few instructions), the longer routine headers, the interval comments and pictures of 34 object types.
Measured in the emulator with edited RAM: cannon, tree monster, cymbal monkey (scripts and logs in scratch/fa/).

## Residual uncertainties and limits
- Some wrong or imprecise comments probably remain; the whole source was not reread and data comments were not sampled.
- Unknown: purpose of four unused sounds, names of characters B-F, origin of the kana tiles.
- 3,752 of 18,938 opcodes never seen running; two code regions (types $4E, $4F) never run at all.
- The king's orb and status bar figures come from the code only.
- US release year 1990 and platform genre confirmed from two sources; the exact day is disputed.

## Left to the coordinator
Ledger entry in analysis/progress.md, archive-options.json and the archive. No further analysis round is needed.
