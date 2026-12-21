# Disassembly progress

## Round 1 - disassembly phase - complete
ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

| Bank (32 KiB) | Code | Data | Text | Image | Padding | Unknown |
|---|---|---|---|---|---|---|
| header | 0 | 16 | 0 | 0 | 0 | 0 |
| 0 | 12593 | 4038 | 2771 | 12912 | 454 | 0 |
| 1 | 1616 | 1834 | 20505 | 8109 | 704 | 0 |
| 2 | 506 | 558 | 31405 | 0 | 299 | 0 |
| 3 | 1819 | 2395 | 21633 | 0 | 6921 | 0 |

- 639 regions; 311 code regions, of which 50 are Observed (every instruction fetched) and 261 Static.
- Sampled execution coverage (separate metric): 2,174 of 7,739 traced instructions in ordinary play; 1,185 distinct opcodes in RAM-patched runs (the two sets overlap). Tracing ran only for selected frames, so this is a lower bound.
- Checkpoints: baseline, pass-001. Verification: `analysis/pass-001-verification.json`, byte_identical true; map valid.
- Evidence: `analysis/investigation.md`; gameplay: `analysis/scenarios.json`, `analysis/gameplay.md`; toolkit: `analysis/toolkit-issues.md`.
- Commentary and editorial review have not been done. Next: commentary phase.
- The map was built with `analysis/tools/annotate.py commit`. That command is blocked since round 2, because it would lose the corrections.

## Round 1 - commentary phase - complete
- All 639 regions and 751 units reviewed in `commentary/review.json`; `verify` byte-identical; `audit` passed.
- Source: `commentary/source/` (authoritative). Notes: `commentary/progress.md`, `editorial-audit.md`, `uncertainties.md`.
- Operands are symbolic except 546 plain immediates and four zero-page compares. No placeholder labels.
- All 32 question sets were decoded statically as a format check (`analysis/tools/commentary/check_sets.py`).
- No emulator runs in this phase. The map was not changed.
- Handoff and classification points: `analysis/handoffs/round-1-commentary.md`. Next: redirect phase.

## Round 1 - redirect phase - complete
- Input pass-001: 131088 / 131088 bytes classified, 0 unknown. ROM, map, state and source unchanged.
- Seven ready leads (R1-L01 to R1-L07): 4 bytes Code to Data, one 1-byte boundary move, three splits of caller-less entries, label sync, one evidence note.
- All six commentary questions answered; two-player, three-player and a natural end of round 1 reached.
- Release year 1989 corroborated by readable sources.
- Handoff: `analysis/handoffs/round-1-redirect.md`. Next: disassembly round 2 for the leads, then commentary corrections.

## Round 2 - disassembly phase - complete
ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

| Bank (32 KiB) | Code | Data | Text | Image | Padding | Unknown |
|---|---|---|---|---|---|---|
| header | 0 | 16 | 0 | 0 | 0 | 0 |
| 0 | 12589 | 4042 | 2771 | 12912 | 454 | 0 |
| 1 | 1616 | 1834 | 20505 | 8109 | 704 | 0 |
| 2 | 506 | 558 | 31405 | 0 | 299 | 0 |
| 3 | 1819 | 2395 | 21633 | 0 | 6921 | 0 |

- Correction pass over leads R1-L01 to R1-L07: all accepted, except eight of the 153 names in R1-L06 (they would be duplicates).
- 4 bytes changed from Code to Data; 685 regions (was 639); 314 code regions, 51 Observed and 263 Static.
- No new emulator runs; execution coverage is as in round 1.
- Checkpoint pass-002, `analysis/pass-002-verification.json`: byte_identical true, map valid, every byte in exactly one region.
- Script: `analysis/tools/apply_round2.py`. Ledger: `analysis/investigation.md`. Toolkit: `analysis/toolkit-issues.md` (nothing new).
- Handoff with the list of changed regions: `analysis/handoffs/round-2-disassembly.md`. Next: commentary phase, to carry the reviews over and make the corrections.

## Round 2 - commentary phase - complete
- Input pass-002, 685 regions. Round 1 commentary moved unchanged to `analysis/round-1/commentary/`; fresh baseline prepared; round 1 source carried over.
- All 685 regions and 750 units reviewed in `commentary/review.json` (rebuilt by `analysis/tools/commentary/carry_review.py`); `verify` byte-identical; `audit` passed; reading copy refreshed.
- Redirect and disassembly corrections applied; five labels starting with "Unused" renamed in the source; eight wrong statements fixed after a full reread.
- Screen text now `.incbin` slices of the image; archive recipe check: recipe ok, render equal True.
- No emulator runs. ROM, map and state unchanged.
- Handoff: `analysis/handoffs/round-2-commentary.md`. Next: redirect (map label renames, archive policy question).

## Round 2 - redirect phase - complete
- Input pass-002: 131088 / 131088 bytes classified, 0 unknown, 685 regions. ROM, map, state, source and commentary unchanged.
- One ready lead, R2-L01: rename five map regions to the source names (labels only, 76 bytes; no kind, boundary or provenance change).
- `BoardFrame` computer row confirmed in a RAM-patched run (scenario `computer-row`); no correction needed.
- Static sweep (vectors, far calls, frame handlers, dispatch tables, straddling instructions, text slices, review locations): no structural defect. One commentary nit: character code $66 (P-in-circle sign) is missing from the code list in `game.asm`.
- Archive policy (numeric rows): coordinator decision, no action.
- Scripts and logs: `analysis/redirect/round-2/`; ledger: `analysis/investigation.md`. Handoff: `analysis/handoffs/round-2-redirect.md`. Next: a light disassembly pass for R2-L01, then commentary re-prepare.

## Round 3 - disassembly phase - complete
ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

| Bank (32 KiB) | Code | Data | Text | Image | Padding | Unknown |
|---|---|---|---|---|---|---|
| header | 0 | 16 | 0 | 0 | 0 | 0 |
| 0 | 12589 | 4042 | 2771 | 12912 | 454 | 0 |
| 1 | 1616 | 1834 | 20505 | 8109 | 704 | 0 |
| 2 | 506 | 558 | 31405 | 0 | 299 | 0 |
| 3 | 1819 | 2395 | 21633 | 0 | 6921 | 0 |

- Correction pass for lead R2-L01 only: five region labels renamed (ids 64, 170, 657, 287, 329); verified, applied. No kind, boundary, provenance, comment or evidence change; 685 regions as before.
- Diff of `maps/current.json` against `maps/pass-002.json`: exactly those five labels. `label_diff.py` now lists only the 13 unlabeled padding regions.
- No emulator runs; execution coverage as in round 1.
- Checkpoint pass-003, `analysis/pass-003-verification.json`: byte_identical true, map valid, 0 unknown.
- Script: `analysis/tools/apply_round3.py` (asserts, then map.load / annotate / validate / save / export). Toolkit: `analysis/toolkit-issues.md`, no toolkit issues found in this pass.
- Handoff: `analysis/handoffs/round-3-disassembly.md`. Next: commentary re-prepare (carry reviews; $66 note and optional `@ChooseAmount` wording from the round 2 redirect).

## Round 3 - commentary phase - complete
- Input pass-003 (five labels changed from pass-002, all already used by the source). Round 2 commentary moved to `analysis/round-2/commentary/` (33 files, hashes checked after the move); fresh `prepare`; round 2 `.asm`/`.inc` carried; other `source/` files equal the new `before/`.
- Review carried by physical range: 685 regions, 750 units, all reviewed; every location is its own label line inside its region.
- Source edits: $66 (P-in-circle sign) added to the character code list in `game.asm`; `BoardFrame` `@ChooseAmount` comment states the low-two-bits rule instead of "one time in four". `uncertainties.md` note made precise the same way.
- `audit` passed (685/750, editorial_audit reviewed); `verify` byte_identical true; reading copy refreshed; recipe check `recipe ok`, `render equal True`.
- Handoff: `analysis/handoffs/round-3-commentary.md`.

## Round 3 - redirect phase - complete
- Input pass-003 (131088 / 131088 classified, 685 regions). ROM, map, state, source and toolkit not changed. No emulator runs.
- No ready leads; empty pass recorded in `analysis/leads.json`.
- Checks (`analysis/redirect/round-3/diff_check.py`, log beside it): map and source labels agree (only the 13 unlabeled padding regions are listed); pass-003 vs pass-002 is exactly the five R2-L01 labels; commentary round 3 vs round 2 is the $66 note, the `@ChooseAmount` wording and the five labels in `mapping.json`; `review.json` otherwise differs only in line numbers; rebuilt image equals the ROM. No unintended change.
- Round 2 rejection review reused: its premises are unchanged and still sound; no corrected premise or new discriminating test.
- `analysis/scenarios.json`: all 18 milestones visited, none attempted or deferred.
- Handoff: `analysis/handoffs/round-3-redirect.md`. Another cycle is not justified.

## Coordinator summary - terminal handoff (2026-12-20)
- Rounds run: 1 (disassembly, commentary, redirect), 2 (disassembly, commentary, redirect), 3 (disassembly, commentary, redirect). Each phase was a separate sequential worker; handoffs are in `analysis/handoffs/`.
- Final checkpoint: pass-003 (`maps/pass-003.json` = `maps/current.json`, sha256 7486b252...). `analysis/pass-003-verification.json`: byte_identical true; map validate ok.
- ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown). 685 regions: Text 76314, Image 21021, Code 16530, Data 8845, Padding 8378 bytes.
- Commentary: round 3 `audit` passed (685 regions, 750 units reviewed, editorial audit reviewed), `verify` byte-identical, reading copy refreshed. `analysis/tools/check_archive_recipe.py` gives `recipe ok` / `render equal True`.
- Leads: R1-L01..L07 and R2-L01 verified; round 3 redirect produced none. The round 2 rejection review (`analysis/handoffs/round-2-redirect.md`) was inspected by the coordinator and reused in round 3 on unchanged premises. Its weakest classifications are the 1-byte `LoneReturn` (0:$907C, Code/Static, position only), caller-less fragments, the never-entered `CheckResponse` tail and the Delay copies in banks 1-3. These are documented as "no reference found", not as dead.
- Whole-ROM contract: every byte classified with evidence, annotations, valid maps, final editorial audit and byte-identical verification are all met. Execution coverage is sampled (Observed provenance on a minority of code regions). It is a separate metric.
- Coordinator decision: numeric data rows rebuilt from baseline character references are within `recipe()`'s documented contract. No change.
- Archive preparation: `archive-options.json` selects the handoffs and round 1 commentary history; superseded copies under `analysis/round-1|2/commentary/` are omitted. No archive was executed.
- Incident: in round 1, the redirect worker ran `pkill -f 'romatlas serve'`, which could match other workspaces' servers. The other batch's job active at that time (Jeopardy!, 31b1ce74...) later archived successfully. No damage was found. Later workers were told to stop only their own PIDs.
- Toolkit issues: TK-001 (confirmed bug, NES `emulator.input` ignores the documented form) and TK-002 (missing feature, cheap coverage tracing), see `analysis/toolkit-issues.md`. Neither is blocking.
