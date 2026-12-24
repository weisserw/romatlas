# Final editorial audit

Date: 2026-12-23. Map: pass-003. Source: source/game.asm, sha256 388de7d969ba91d25ca48067f093526eb1d63ebc718a7c90e61a076cbb5a2877.
The source rebuilds the ROM byte for byte. Edits were made in notes/ and applied with tools/annotate.py.

## Scope and method
This was a review of selected parts, not a reread of the whole source.

| Check | Extent |
|---|---|
| Corrections and sound descriptions of the round 2 redirect | All 7 and all 4, against code and logs |
| Random comments against the code | 92 from all 13 code banks: 66 at first, 26 more after the first fixes |
| Comments inside routines, read with about 2 instructions before and 7 after | All 917 |
| Routine headers of nine or more words, read for contradictions | All |
| Code behind the main interval and scanline comments | Done, because the redirect had found a pattern there |
| Broken references, old names, unnamed targets, repeated comments, unit coverage | By script, whole source |
| Appearance of enemies and characters | Pictures of 34 object types |
| Three intervals measured in the emulator | Wall cannon, tree monster, cymbal monkey |

The random samples may overlap the 93 comments checked in the redirect, whose list was not kept.

## Result of the random check
6 of 92 comments needed a fix (6.5%):
- **3 were wrong or imprecise (3.3%):** the animated item is the key, not the extra life; the closing time of the sea cannon was one frame off; the water beast is green, not purple.
- **3 were right but stood at the wrong instruction.**

## Findings, all fixed
- **Intervals:** a timer loaded with N and acted on at 0 takes N+1 frames, and some enemies pause between actions. Fixed for the rabbit, eye dropper, vulture, puffer fish, water beast, sea cannon, king's orb, tree monster and cymbal monkey, and for the split line counts of the New York scene and the status bar.
- **Positions:** about a dozen notes moved to the instruction they describe.
- **Contradictions:** the crab's surface flag and the cloud movement in the airship scene.
- **Too certain:** the kana tiles are now "probably" left from the Japanese version.
- **Name:** ANIM_EXTRA_LIFE is now ANIM_KEY_BLINK.
- **Appearance:** after the colour error, all colour words in the notes were searched. No other comment gives an enemy a colour. The pictures contradict no other name, but several objects are too small or dark in them to judge.

The audit also caught a mistake of its own: a first correction of the cymbal monkey said 16, 32 or 48 frames. Measurement gave 17, 33 or 49.

References, names and coverage: no broken symbol, no address-derived label, no uncommented named routine. Every one of the 384 code regions is covered by reviewed units.

## Residual uncertainties
See uncertainties.md. The main ones are the purpose of the four unused sounds, the names of characters B-F and the origin of the kana tiles.

## Limits
- At the rate found in the random check, some wrong or imprecise comments probably remain. Reading a comment beside a few instructions does not prove it.
- Comments on data were not sampled.
- 3,752 of 18,938 opcodes were never seen running. Most runtime evidence used edited RAM.
- The 121 frames of the king's orb and the status bar line counts come from the code and were not measured.
- Six object types gave no picture: $15, $1A, $2D, $49, $51 and $5E.
- Nothing here claims full hardware or game compatibility.

## Later edit
On 2026-12-23, after the audit, 237 text rows were respelled as hexadecimal bytes for archiving, with no change to comments, labels or assembled bytes. Current game.asm sha256: fe9a52dda1dbf3e3daeadf42f37407c61b1f4c02a9b7952ffacbc6037f7be473. See archive-repair.md. The hash at the top is the audited listing before that edit.
