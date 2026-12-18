# Commentary progress

Source files under source/ are generated from authored notes: edit notes/*.txt,
then run `sh commentary/tools/check.sh` (build + byte identity check) and
`python3 commentary/tools/review.py`. `tools/dense.py BANK START END` is the reading
view, `tools/build.py gaps BANK` lists unnamed or uncommented items, `tools/build.py raw`
counts raw operands, `tools/thin.py` lists long routines with short comments.

| Bank | Live code | Stale tail / footer | Verified |
|---|---|---|---|
| 0-4, 7 | done | done (stale labels repeat the live names; bank 7 has none) | byte identical |
| 5, 6 | done | done | byte identical |

CHR: 32 pages described (notes/chr.txt).

## Round 2 (pass-002, 1690 regions)
- Previous tree kept in analysis/round-2/commentary-pass-001. Fresh baseline from pass-002; notes, tools and review credit carried over by physical range. 1687 regions have the same range; 1240, 1689 and 1690 are new or changed and were reviewed again.
- All 12 corrections of analysis/round-1/redirect-handoff.md were checked against the code and applied.
- First pass over every live bank by sampling (the full reading followed, see below): wrong statements corrected, short comments extended, vague branch labels named by their condition, five numeric table bases in live code replaced by symbols.
- core.py now stops when one address has two comments; four comments had been lost that way.

## Round 2 full proofread
Every instruction of the live code was read in address order with its notes in place (`tools/proof.py BANK START END`). "Lines" counts changed or added note lines against analysis/round-2/commentary-proofread/notes-before. Not every line was a factual error; some only complete a comment.

| Bank | Read in full | Lines | Byte identical after | Most significant corrections |
|---|---|---|---|---|
| 0 | yes | 30 | yes | command $9E condition, RestartIfAlone is AllowRestart, record header 9 bytes, noise sweep adds |
| 1 | yes | 43 | yes | inverted labels in the speed helpers, Leaper and Splitter behaviour, RockCore without hitbox in two states |
| 2 | yes | 20 | yes | stalker parameter is a background type, beam tower and crawling block directions, level bonus uses the new scene |
| 3 | yes | 16 | yes | board scroll limits, message window drawn in vertical strips, special stage step cost read from code |
| 4 | yes | 21 | yes | shotDelay is shotsLeft (volleys), computer input plan, Baragon crouch, Gezora defeat picture |
| 5 | brief check (data and stale code) | 0 | yes | sky and story strips decoded to the stated sizes |
| 6 | yes | 5 | yes | story font alphabet, CAST step clears one byte per page only, bank trailer |
| 7 | yes | 39 | yes | story text instead of skyline, InitVideo rendering on, arena widths, level tally, password screen keys |

Also changed: 6 lines in ram.txt, 2 in const.txt, 1 in chr.txt. Stale tails: labels and range notes checked, code not read again.

## Round 3 (pass-003, 1693 regions)
- Previous tree kept in analysis/round-3/commentary-pass-002. Fresh baseline from pass-003; notes, tools and review credit carried over by physical range. 1689 regions have the same range; 1013, 1691, 1692 and 1693 were reviewed again.
- All six corrections of analysis/round-2/redirect-handoff.md checked against the code and applied.
- Bank 5, chr, const, ram and hardware notes checked against the source; stale tails compared by script. Findings: editorial-audit.md.
- build.py now fails when a note is faulty; before, check.sh could verify the previous source.
- Deferred ranges: none.

| Notes | Changed or added lines |
|---|---|
| const | 82 |
| ram | 49 |
| bank 1 / 2 / 3 / 4 / 5 / 7 | 5 / 3 / 14 / 3 / 28 / 5 |
| bank 0, bank 6, chr, hardware | 0 |

## Checks on the final source
See editorial-audit.md. Open meanings: uncertainties.md.

Status: phase complete.
