# Round 3 commentary handoff

- Input: pass-004 and round-03-disassembly.md. Output: commentary/, prepared again from pass-004.
- The complete round 2 commentary is in ../round-3/commentary-round-2/. Only its two game.o files were removed; a rebuild recreates them.
- The map, state, ROM and toolkit were not changed.

## Review
- 891 of 891 regions and 533 of 533 units are reviewed.
- 885 region records have the same text as in round 2 and keep that credit. For some, only line numbers moved.
- 6 records were revised: the two fallback bytes, and four records touched by the comment fixes below.
- Region 355 ($ACF2) needed no edit. The source already used `AnimateLetterToSlot`.

## Comments corrected
| Routine | Before | Now |
|---|---|---|
| `TaskFollowSongBeat` ($ED1B) | `beatCounter` returns to 0 at the start of some notes | It only counts down and wraps. The reset at $ED27 is never reached: the branch at $ED25 still sees the result of the compare at $ED1E. No recorded run executed it |
| `UpdateCookieMonster` ($EEBC) | a hop starts on every eighth tick | The next hop waits for a multiple of eight ticks after he lands. A hop takes about 64 frames, eight ticks about 19 |
| `RunMachine` ($C6DA) | every piece's exit comes from its connection flags | A character has no fixed exit; `ChooseRunDirection` picks one |

## Readability
- Every routine and table has a role-based name and a comment. Music voice tracks are covered by their song's comment.
- This pass checked the changed places and a sample from the sound, wheel, splash-menu, splash-machine, dance and title modules. It also ran a flag check over all decoded code, looking for fixed branches and unreachable instructions.
- It was not a full reread. The sample found three inexact comments that round 2 had passed, so a few similar ones may remain in the parts not sampled.

## Fallback record
- Files 12787 ($B1E3) and 25491 ($E383) are generic Data only by the user's authorization of 2026-12-28. Not proven.
- Code or data is undecided. Each could be a stray RTS or a dead constant. No reference was found.
- The other 65550 bytes rest on evidence. See round-03-disassembly.md.

## Verification
- `verify`, `read` and `audit` passed. The rebuild is byte-identical: ../round-03-commentary-verification.json.

## Still uncertain
- See ../../commentary/uncertainties.md: the two bytes, data without a known reader, some inferred meanings, three behaviors read from the code but not checked in play, and routines without a caller.

## Tools
- ../tools/srcgen.py: a region with Manual provenance is treated like an unknown one, so its full note goes into review.json.
