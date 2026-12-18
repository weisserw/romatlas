# Round 2 commentary handoff

Source baseline: checkpoint pass-002 (1,676 regions). The structural map was not changed. Finished; no range remains.

## Scope
- The round 1 commentary was copied to analysis/round-1/commentary/ and the copy checked (diff and SHA-256) before `commentary.py prepare`. Names and comments were carried over by address; the changed regions got new text.
- Accuracy reread: all 1,160 code regions (43,541 bytes) in banks 0 to 7 were read again next to their comments and names. The exact ranges are in commentary/progress.md.
- Tables: format and index of all tables checked against their readers; full contents only for small or decoded ones. Scene layouts, sound sequences, sprite frames, wall pictures, dialogue and palettes were sampled.
- CHR page descriptions were checked by counting the scene records that select each page.

## Corrections
- 199 corrections: 129 false or incomplete statements, 42 names, 16 table or string formats, 12 unclear wordings. 40 further rows follow the new boundaries. List: analysis/evidence/r02-comment-fixes.tsv.
- Frequent kinds: swapped direction or side, wrong button, a count or unit that was off, a random or repeated action that is fixed, a wrong caller or state order, and scratch bytes shown under the name of another variable.
- Examples: Down, not Start, steps back at maze doors; the departure sprites are a hand firing a pistol, not a helicopter; in the closing screen of a dialogue only the fourth press of A repeats it; maze beams are permanent without goggles; $0600 marks the side-view engine running as a subroutine, not an ending.

## Redirect corrections
All rows of the table in r01-redirect.md are applied, with this exception:
- 1:8FDE and 2:83C7 keep the OBJ_* field names. Their pointers do point at object records (the new projectile, and the list at $0310). In 1:8147, 1:8600 and 2:8A0F the list reads now show a plain $00.
- Struct bases: indexed accesses in bank 1 use objects_*_base names, and bank 4 uses slot_* names.

## Verification
- `commentary.py verify`: ok, byte identical, ROM SHA-256 4c9fc081...197d77.
- `commentary.py read`: ok, reading copy refreshed.
- `commentary.py audit`: ok, 1,676 regions, 1,160 units, editorial audit present (analysis/r02-commentary-audit.json).
- Input ROM hash unchanged. No emulator run in this phase.

## Leads
- No new structural doubt. analysis/leads.json only got the pass entry; L-021 stays open.
- New semantic findings, possibly game mistakes: 4:AABE, 4:B298, 1:A6B5, 7:FADA, 7:FB00, 7:E693, 6:81AA. They are in commentary/uncertainties.md and were not tested in play.

## Gaps
- The reread was one pass by one reader; some errors may remain, most likely in large tables and in the purpose given for a routine rather than in its steps.
- Object and item identities listed in commentary/uncertainties.md are open.

## Tool changes in analysis/tools
- cm_apply.py knows `VI ADDR name` for indexed operands. cm_review.py and cm_fix.py are new. cm_finish.py is the round 2 version.
