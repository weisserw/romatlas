# Round 2 commentary handoff

Input: maps/pass-005.json. The map and classification are unchanged.

## Result
Complete. 7,942 regions and 4,271 routine units, none pending. `editorial_audit` is pending. `commentary.py verify` reports
byte_identical true, the reading copy is refreshed and `naming_issue()` is clean.

Review credit: 6,742 regions carried over from round 1 (6,429 identical, 313 as part of a larger region), 1,200 reviewed again. The
credit of each region is in analysis/tools/commentary/round-2-credit.json, the method in commentary/progress.md.

All corrections of the round 1 redirect handoff are in the source. commentary/progress.md lists them and the defects found in the
readability pass.

## For the audit
- 1,234 units have only a generated summary; most are two or three instructions that select a number and jump on.
- The purpose lines of about 300 small tables come from the reader and the values. A sample of about 30 was checked against the reading
  code, and the values of all were read; corrections followed from both.
- Pictures without a known object are described by size and palette.

## Leads for redirect
None that would change the commentary. Tables and routines without a reader are listed in commentary/uncertainties.md; the
earlier rounds searched for readers and found none.

## Files
- analysis/round-1/: preserved commentary, notes and SHA256SUMS.
- analysis/tools/commentary/: notes, purpose.py, build.py, carry.py, carrydiff.py.
