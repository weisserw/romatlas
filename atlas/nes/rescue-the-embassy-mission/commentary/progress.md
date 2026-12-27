# Commentary progress

## Round 4 (complete for maps/pass-004.json, final audit passed)

- Fresh baseline from the new map. The round 3 directory and tables are kept in analysis/round-3/.
- The map changed at one byte (file 0x1C2E5): Unknown became generic data by user-authorized fallback, without proof. Its header now says so; its name is unchanged.
- All other names, comments and review records carried over unchanged. 2101 of 2101 regions and 640 of 640 code units are reviewed.
- The source was not reread in full. Mechanical checks over the whole file found no other gap.
- No ranges are deferred. Details: analysis/handoff-r4-commentary.md.

## Final editorial audit after round 3 (passed)

- Source, review records and reading copy are final for maps/pass-003.json. Details: analysis/handoff-final-audit.md.

## Round 3 (complete for maps/pass-003.json)

- Fresh baseline from the new map; the round 2 directory and tables are kept in analysis/round-2/. All 2101 ranges carried over unchanged in extent.
- All code reread once in order (12,132 instructions). Data tables keep their round 2 review.
- 55 headers, 8 notes, 1 branch label and 61 operands changed. Details: analysis/handoff-r3-commentary.md.
- Verification: byte identical. Naming check: no address-like names. The final editorial audit stays pending.

## Round 2 (complete for maps/pass-002.json)

- Fresh baseline prepared from the new map. The round 1 directory and tables are kept in analysis/round-1/.
- Names, comments and review credit were carried over by physical range. 2101 of 2101 region records and 640 code units are reviewed. The 198 data parts of round 1 are now regions of their own, apart from ten second names that were removed.
- 1894 ranges are unchanged from round 1; 1789 of them have identical text. 207 ranges are new (9,239 bytes, all data) and were reviewed again from their decoded values and structure. List: analysis/r2/commentary-carryover.json.
- Read again this round: all 58 routines of 40 or more instructions and about 80 shorter ones near them or affected by the findings. The rest keeps its round 1 review.
- 129 short notes added in 51 routines. Corrections are listed in analysis/handoff-r2-commentary.md.
- Verification: byte identical (commentary/verification.json). Naming check: no address-like names.
- Deferred: the final editorial audit stays pending. Uncertainties are in uncertainties.md.
- To change names or comments, edit tools/commentary/ and rebuild. A direct edit of source/game.asm is lost on the next build.
