# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 local confirmation

Smash TV NES by title and header. Exact release unresolved. The local menu, room names and transition code supplied the experiments directly. No external guide used. See [routes](scenarios.json) for reproduction. Start advances through four controller modes. Right+A enters battle. In bank 3 the mode loop at $C03B reads edge bits and wraps $0638 modulo four. Fixed $E0AA compares combined controller state with $44 before calling bank 3 $C0BA, a potential circuit picker, untested. The first arena, later boss introductions and artificial terminal screens are distinguished in the checklist. $0292 and $0293 index room and circuit, $0295 drives horizontal scroll and wraps before the next room load at $F50E.

## Coordinator identification

[US cartridge record](https://nescartdb.com/profile/view/927/smash-tv) matches both local chip CRC32 values (PRG 2989EAD6, CHR 6FAE4C9D) and MMC3. [Arcade History](https://www.arcade-history.com/game/55560/smash-t.v.-model-nes-5v-usa) corroborates Smash T.V., US NES 1991, the dual-controller shooting option and a level select recipe. Test Down+B held during a Start tap on controller selection against the local $44 comparison. The release year is external metadata.

### Verified controller shortcut

From m0.snap (mode screen loading, frame 500), hold Down+B for 60 frames, add Start for 5 frames, keep Down+B for 120 more, release for 25. Leave P2 neutral. RAM $0270 reads $44 on release of Start. [Circuit Warp](d1/pick4.png) has three entries. Down for five frames changes $0293 from 0 to 1. Release for 10 then Start for 5 and release for 80. The host scene retains circuit 2, confirmed by [RAM](d1/pickDone.ram). Bank 3 $C0F5 handles Down/Up wrap then Start. This confirms the sourced shortcut without edits.
