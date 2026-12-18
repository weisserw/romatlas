# Commentary progress

## Final acceptance (pass-002): complete

Every code routine of banks 0-7, 11, 14 and 15 was checked against its
instructions, and lead L-008 is applied. Records: analysis/factcheck/part-a.md
(banks 3, 4, 5), part-b.md (banks 6, 7, 2, 11) and part-c.md (banks 14, 15, 0, 1,
introduction, definitions, stage data formats). No range remains.
`editorial_audit` is reviewed, `audit` passes with 2130 regions and 860 units, and
the rebuild is byte-identical. See editorial-audit.md and
analysis/handoff-commentary-final.md. The round 2 record follows.

Part edits are in analysis/factcheck/part-*-edits/ and must not be applied twice.
After any edit run `tools/apply.py --write`, `tools/review.py` and `audit`.

## Round 2

Round 2 complete for pass-002. All 2130 regions are covered, none remain.
The round 1 commentary is kept whole in analysis/round-1/commentary/.

| Range | State |
| --- | --- |
| Banks 0-7, 11, 14, 15 (code and tables) | Round 1 notes carried by physical offset; names, boundaries and bank views corrected |
| Banks 8-10 (stage data) | Carried; formats described, streams numbered within each stage, not described one by one |
| Banks 12-13 (music) and the sounds in bank 11 | Carried; streams kept as bytes |
| Character data, 128 banks | Carried; three group descriptions corrected |

Of the 2130 regions, 2006 have the extent and kind they had in round 1, and 1830
of those also kept their summary. The other 124 regions have a new extent.

`source/game.asm` is rendered by `tools/apply.py --write` from `notes/` and the
frozen baseline. The tool refuses to write if game.asm has other edits. To
continue, edit the notes and render again, or edit game.asm directly and stop
using the tool. Then run `tools/review.py`, `verify` and `read`.
`tools/round2_edits.py` records every note edit of round 2. It applies to the
round 1 notes and must not be run again on the current ones.

Checks: `tools/runs.py`, `tools/ptrscan.py`, `tools/flagcount.py`. Results are in
analysis/handoff-commentary-r2.md.

## Archive repair (2026-12-17)

After this record, 177 quoted text rows of game.asm were respelled as equal hexadecimal
bytes so that the source can be archived. Lines, labels and earlier comments are unchanged; the
audit and the byte-identical rebuild passed again. Source hashes given above are
those before the repair; the current one is in commentary/audit.json. See
commentary/archive-repair.md.
