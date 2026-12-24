# Commentary progress

Notes in `commentary/notes/` are the editable master; `commentary/tools/apply.py` writes `source/` and `review.json` from them. `commentary/tools/build.sh` checks the rebuild.

Done (names, comments, branches, data): all banks, 0-31, and the 128 CHR pages.

Round 2 (input `maps/pass-004.json`): leads RD-001, RD-003 and RD-006 to RD-012 applied, final editorial pass done, `verify` and `audit` passed. How each part was read is in `editorial-audit.md`; open points are in `uncertainties.md`. The round 1 state is kept in `analysis/round-01/commentary/`.

Remaining: no code or data range is pending.

Execution coverage is separate: 13,005 opcode starts were observed in round 1; the rest of the code is known from static tracing.
