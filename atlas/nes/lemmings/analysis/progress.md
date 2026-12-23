# Disassembly progress

## Coordinator status
- Round 1 finished. Terminal handoff: whole-ROM classification complete, final editorial audit passed, ready for archive (not executed).
- Game appears to be Lemmings (NES, MMC1, 128K PRG + 128K CHR); US 1992 release well supported, not proven.

## Phase log
| Round | Phase | Input checkpoint | Output checkpoint | Outcome |
|---|---|---|---|---|
| 1 | disassembly | none | pass-001 | complete; ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). [handoff](handoffs/round-1-disassembly.md) |
| 1 | commentary | pass-001 | commentary/source (map unchanged) | complete after one resumption for notes inside long routines; byte-identical. [handoff](handoffs/round-1-commentary.md) |
| 1 | redirect | pass-001 + commentary | unchanged map | complete; leads R1-01 to R1-14, 8 comment-only ready, 0 reclassifications. [handoff](handoffs/round-1-redirect.md) |
| 1 | final commentary + audit | pass-001 + redirect leads | unchanged map; commentary/audit.json | complete; 669 regions and 307 units reviewed, byte-identical. [handoff](handoffs/round-1-final-commentary.md) |

## Terminal handoff
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- Checkpoint pass-001; maps/current.json equals maps/pass-001.json. Coordinator reran coverage, map and store validation, and the commentary audit.
- No second disassembly round: redirect proposed no byte or boundary change, and its comment corrections are applied.
- Open questions about meaning (not classification): commentary/uncertainties.md. Toolkit: toolkit-issues.md (TI-001, not blocking).
- Archive selection: archive-options.json. No archive was run.

## Pass 001 (disassembly worker)
Checkpoint pass-001: byte-identical, map valid (analysis/pass-001-verification.json).

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

| Area | Code | Data (incl. text, images, padding) | Unknown |
|---|---|---|---|
| Header | 0 | 16 | 0 |
| PRG banks 0-5, each | 274 | 16110 | 0 |
| PRG bank 6 | 3198 | 13186 | 0 |
| PRG bank 7 | 12333 | 4051 | 0 |
| CHR (128 KiB) | 0 | 131072 | 0 |

- 669 regions, all labelled, with evidence text. Remaining unknown ranges: none.
- Execution coverage (separate from classification): 4,493 of 7,180 static instruction starts in banks 6-7 observed; analysis/observed-prg-offsets.json.
- Rebuild the map: `python3 analysis/scripts/annotate.py` (starts from maps/baseline.json).
- Details: investigation.md, gameplay.md, scenarios.json, toolkit-issues.md.
