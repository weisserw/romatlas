# Commentary progress

Input checkpoint: pass-001. Commentary complete, corrections from round 1 redirect applied, final editorial audit done.

| Item | Reviewed / total |
| --- | --- |
| Review entries | 3449 / 3449 |
| Code regions with a unit | 549 / 549 |
| Routines opening with a purpose comment | 549 / 549 |
| Review units | 1686 |
| Immediate operands shown by name or character | 1217 / 2581 (384 before the final review) |
| Constants | 413 (174 before) |

- Order of work: RAM and constant tables, code banks 9-F, behavior scripts, data banks 0-8, CHR, round 1 corrections, editorial review.
- What was read in full and what was sampled in the final review: see [editorial-audit.md](editorial-audit.md). Open points: [uncertainties.md](uncertainties.md).
- The source is generated. Edit the annotations in `analysis/tools/commentary/bank_*.txt` and the `cm_*.py` tables (`cm_imm.py` holds the constants and the rules for immediates), then run `analysis/tools/cm_apply.py`, `analysis/tools/cm_archive_text.py` (strings to hex, needed for the archive), `commentary.py verify`, `analysis/tools/cm_review.py 0-f,chr`, `commentary.py read` and, at the end, `commentary.py audit`. Hand edits in `commentary/source` would be lost.
- Verification: byte-identical (commentary/verification.json).
- Archive repair: 186 text rows respelled in hex, see [archive-repair.md](archive-repair.md).
