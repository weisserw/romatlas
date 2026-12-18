# Final editorial acceptance

Accepted for checkpoint pass-002. The gates below were checked on the final source, after the last edit.

## What was reviewed
- Every code routine of all eleven code banks (0 to 7, 11, 14, 15) was read against its instructions in the final fact check.
  Part A covers banks 3, 4 and 5, part B banks 2, 6, 7 and 11, part C banks 0, 1, 14 and 15. The records are in
  analysis/factcheck/part-a.md, part-b.md and part-c.md, with every changed note as old => new.
- All 69 corrections from redirect round 2 were checked one by one. They are applied except where the fact check showed the correction itself to be wrong; the part files name those.
- Introduction, RAM, object field, flag and type definitions were compared with the code that uses them.
- The formats of the stage data were compared with the routines that decode them. The single map rows, overlay rows, music streams and story texts were not described one by one.
- Character data is described by group, from rendered sheets.

## Findings of the last pass
- Every inventory entry is reviewed: 2130 regions and 860 units, with summaries and valid source lines. 1013 region or unit summaries of data name the reader of the data instead of carrying a text of their own. 132 branch targets are summarised from their position.
- The bank headings, written in round 1, had never reached the source because of a fault in the rendering tool. They were checked, corrected and are now in place.
- No identifier in a comment is undefined, and no replaced name is left in the prose. The `phase1` fields in review.json keep the labels of the frozen map and may therefore differ from the source.
- No name contains an address, and no memory operand is a bare number.
- No run of 60 or more instructions is without a comment.
- A random sample of 14 headed routines from banks 2 to 7 and 11 was read again at the end. It showed no wrong statement.

## Limits
- The audit tool checks inventory, names and the rebuild. It does not judge the text.
- Most statements rest on reading code and data. Those seen in a run say so here or in the source.
- Each routine was read once in this fact check, by one reader, and the earlier text had many errors. Single mistakes may remain.
- Open meanings are listed in uncertainties.md. They do not affect classification or the rebuild.
- No claim is made about full hardware or game compatibility.

## Archive repair (2026-12-17)

After this record, 177 quoted text rows of game.asm were respelled as equal hexadecimal
bytes so that the source can be archived. Lines, labels and earlier comments are unchanged; the
audit and the byte-identical rebuild passed again. Source hashes given above are
those before the repair; the current one is in commentary/audit.json. See
commentary/archive-repair.md.
