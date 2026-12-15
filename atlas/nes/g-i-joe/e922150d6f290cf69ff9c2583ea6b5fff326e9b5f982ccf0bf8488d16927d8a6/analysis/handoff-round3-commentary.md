# Handoff: round 3, commentary (2026-12-15)

- **Scope:** commentary for checkpoint pass-003 (2,896 regions, map sha256 55f45999). The map and analysis/state.json were not changed.
- **Source:** commentary/source, generated from commentary/annot by analysis/tools/mksource.py. Read commentary/annot/README before editing.
- **Open by design:** editorial_audit in review.json is pending.

## Inherited from the interrupted worker
Its edits were found by comparing with analysis/round-2 and were all kept:
- Names and notes for the new regions: flash palettes, exit areas, blow sequences, frame lists, shot and gun paths, overlay parts, sound pieces, interrupt tables.
- annot/ov.txt: the overlay code in the CHR stream is now listed instruction by instruction.
- The Condor renames, and about 35 corrected statements in older notes (estimated from the comparison).

How far this was checked:
- A fresh mksource.py run gave the same source as the one left behind.
- The items listed in the two handoffs were checked in the generated source. One was missing, the two unused callers of SoundSection_01D4; it was added.
- By bytes: note periods (73), flash sequence, LEVEL and WEAPON texts, Fang times, gun path ends, sine table.
- Overlays: seven of the 24 were compared with their disassembly (stream $0010, $1133, $1CBE, $1DE7, $1E24, $2579, $2720; the ends of some long lines were not shown); no wrong statement found. The notes of the others were only read.
- The other inherited corrections were read, but not each one was recomputed.

## Long runs
All 577 stretches of 20 or more instructions without a comment were read against the code. 771 block notes were added.

| Bank | Runs before | Runs left | Notes added | Wrong statements found |
|---|---|---|---|---|
| 6 | 34 | 4 | 62 | 2 |
| 7 | 77 | 20 | 104 | 1 |
| 8 | 57 | 6 | 92 | 0 |
| 9 | 71 | 12 | 130 | 0 |
| 10 | 73 | 27 | 92 | 0 |
| 11 | 3 | 3 | 0 | 0 |
| 12 | 56 | 21 | 64 | 1 |
| 13 | 64 | 25 | 79 | 0 |
| 14 | 80 | 53 | 67 | 0 |
| 15 | 62 | 27 | 81 | 0 |
| Total | 577 | 198 | 771 | 4 |

The wrong statements, all corrected:
- **6:$9500:** Raptor's smoke rises; the note said it sinks.
- **6:$9755:** the bird rises when Raptor is beaten; the notes and four names said it falls (now Raptor_BirdLeaves, Raptor_ReleaseBird, Bird_AwayDraw, ST_BIRD_AWAY).
- **7:$BBE2:** the X speed of Destro's jump is an 8.8 value, not a 24-bit quotient.
- **12:$862B:** the name and note covered all five flash palettes; the region is now only the first.

Smaller changes: one spelling error in the blow table notes, one remark about an older note removed from 12:$8E8D, and the table addresses at 10:$86EE-$8702, $8AC6 and $8B3A written with their labels.

## Verification
- `commentary.py verify`, run after the last source edit: ok, byte-identical, sha256 e922150d...d8a6.
- review.json: 2,896 regions and 2,965 units reviewed, 0 pending. Of the data regions 264 have a hand-written note and 1,923 were named and checked by script; the summaries say which. Credit for routines is carried over from round 2, where they were read.
- Reading copy refreshed. input/game.nes, analysis/state.json and maps/current.json are unchanged.

## Remaining gaps
- 198 long runs still have no comment inside. The ones of 27 or more instructions were looked at again: mostly unrolled copy loops and short labelled steps that the header or the notes before and after cover.
- Nothing was run in the emulator in this phase.
- Meanings that stay open are in commentary/uncertainties.md.

## Leads
- **L-25 (new, ready):** confirm in a run that Raptor's bird rises. No change of the map expected.
- No lead for a new border or a change of kind was found.

## Tools
New in analysis/tools: addnotes.py, notepos.py, delnotes.py. The old caches of pass-002 in analysis/scratch (ins.json, loc.json, names.json, walk.pkl) were left in place.

## Addendum: after redirect (2026-12-15)
All routines were reread and corrected after this handoff was written, and the editorial audit is done. Counts above describe the state before that. Current state: commentary/editorial-audit.md and analysis/reading-pass.md.
