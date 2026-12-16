# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Coordinator log

- Round 1 / phase: disassembly (pass-001) — STARTED 2026-12-09. Input checkpoint: none (fresh workspace).
  Handoff expected at analysis/handoffs/round-1-disassembly.md.

## Round 1 disassembly result (pass-001, 2026-12-09)

Status: complete pass (easy gains taken); ROM classification incomplete.

ROM classification: 98.60% (516946 / 524304 bytes classified; 7358 bytes unknown).

- Game: F-117A Stealth Fighter (MicroProse 1992), MMC3, 256 KiB PRG + 256 KiB CHR.
- Baseline created (maps/baseline.json, generated/baseline, byte-identical).
- Checkpoint: pass-001 -> maps/pass-001.json, generated/pass-001,
  analysis/pass-001-verification.json: ok=true, byte_identical=true,
  map_sha256 fd7f3aa2911d90be8c684bfbbc97af6b2ef698c48464cbed8738ca7fdf5fdc4c.
- Internal state analysis/state.json (2395 regions), maps/current.json exported, map.validate ok.
- Code 43976 bytes (Observed 17743, Static 26233); Data 472970 (header 16, CHR 262144,
  PRG 210810); Unknown 7358 (all in PRG).
- Execution coverage (separate metric): 17743 PRG bytes in observed instruction runs.

Per-bank (PRG 8 KiB banks; code / observed-code / data / unknown):

| Bank | Code | Observed code | Data | Unknown |
| --- | --- | --- | --- | --- |
| PRG 0 | 0 | 0 | 8074 | 118 |
| PRG 1 | 7883 | 870 | 295 | 14 |
| PRG 2 | 152 | 0 | 7419 | 621 |
| PRG 3 | 7153 | 3910 | 1034 | 5 |
| PRG 4 | 0 | 0 | 7318 | 874 |
| PRG 5 | 4543 | 3112 | 3584 | 65 |
| PRG 6 | 0 | 0 | 8149 | 43 |
| PRG 7 | 4233 | 2803 | 3760 | 199 |
| PRG 8 | 0 | 0 | 8040 | 152 |
| PRG 9 | 5115 | 412 | 3073 | 4 |
| PRG 10 | 0 | 0 | 8055 | 137 |
| PRG 11 | 337 | 0 | 7831 | 24 |
| PRG 12 | 0 | 0 | 8155 | 37 |
| PRG 13 | 1260 | 0 | 6909 | 23 |
| PRG 14 | 0 | 0 | 7748 | 444 |
| PRG 15 | 0 | 0 | 7981 | 211 |
| PRG 16 | 0 | 0 | 7933 | 259 |
| PRG 17 | 0 | 0 | 8018 | 174 |
| PRG 18 | 0 | 0 | 8008 | 184 |
| PRG 19 | 0 | 0 | 7982 | 210 |
| PRG 20 | 0 | 0 | 8037 | 155 |
| PRG 21 | 0 | 0 | 7343 | 849 |
| PRG 22 | 0 | 0 | 7911 | 281 |
| PRG 23 | 0 | 0 | 7953 | 239 |
| PRG 24 | 0 | 0 | 7786 | 406 |
| PRG 25 | 0 | 0 | 7974 | 218 |
| PRG 26 | 0 | 0 | 7962 | 230 |
| PRG 27 | 0 | 0 | 7942 | 250 |
| PRG 28 | 0 | 0 | 7931 | 261 |
| PRG 29 | 0 | 0 | 7989 | 203 |
| PRG 30 | 6008 | 3590 | 2046 | 138 |
| PRG 31 | 7292 | 3046 | 570 | 330 |
| CHR 0-31 | 0 | 0 | 262144 | 0 |
| Header | 0 | 0 | 16 | 0 |

Evidence and method: analysis/investigation.md; scripts analysis/pass-001/.
Leads produced: L-001..L-010 (analysis/leads.json). Scenarios: analysis/scenarios.json.
Toolkit findings: analysis/toolkit-issues.md (TK-001, TK-002 confirmed bugs; TK-003 missing feature; no blockers).
Handoff: analysis/handoffs/round-1-disassembly.md.
- Round 1 / disassembly (pass-001) — DONE. Output checkpoint pass-001 (maps/pass-001.json, generated/pass-001), byte_identical=true.
  ROM classification: 98.60% (516946 / 524304 bytes classified; 7358 bytes unknown). Leads produced L-001..L-010; consumed none.
  Handoff analysis/handoffs/round-1-disassembly.md. Percentage printed to user.
- Round 1 / phase: commentary — STARTED. Input checkpoint pass-001. Handoff expected analysis/handoffs/round-1-commentary.md.

## Commentary round 1 (2026-12-09)
Complete current-source readability pass on pass-001: verify byte_identical=true; reading copy refreshed.
Handoff: analysis/handoffs/round-1-commentary.md. New leads L-011..L-013; toolkit finding TK-004.
- Round 1 / commentary — DONE (gate met: all classified source named/commented, 0 remaining ranges; verify ok byte_identical, game.asm sha256 661cd941…6fff25; reading copy refreshed). Final audit not run (reserved for acceptance). Leads produced L-011..L-013. Toolkit TK-004. Handoff analysis/handoffs/round-1-commentary.md.
- Round 1 / phase: redirect — STARTED. Input checkpoint pass-001 + commentary. Research dir analysis/redirect/r1-<id>/. Handoff expected analysis/handoffs/round-1-redirect.md.
- Round 1 / redirect (r1-a) — DONE. No map change. Handoff analysis/handoffs/round-1-redirect.md; evidence analysis/redirect/r1-a/. Ready leads L-011, L-012, L-014..L-020 give a disposition for all 7,358 unknown bytes; L-005 rejected; mission complete/debrief/promotion/ending/second theatre visited via RAM patches. Toolkit TK-005.
- Round 1 / redirect (analysis/redirect/r1-a/) — DONE. Ready leads L-011,L-012,L-014..L-020 (proposal covers all 7358 unknown bytes; ledger analysis/redirect/r1-a/unknown-ledger.json). L-005 rejected; L-004/L-010 partly verified. New milestones (RAM-patched): mission complete/debrief/promotion, password, campaign ending, Medal of Honor, second theater. TK-005. Handoff analysis/handoffs/round-1-redirect.md.
- Round 2 / phase: disassembly (pass-002) — STARTED. Input checkpoint pass-001. Handoff expected analysis/handoffs/round-2-disassembly.md.

## Round 2 disassembly result (pass-002, 2026-12-09)

- Input checkpoint pass-001 (state restored; 7,358 unknown bytes / 660 ranges = r1-a ledger exactly).
- Verified and consumed ready leads L-011, L-012, L-014, L-015, L-016, L-017, L-018, L-019, L-020
  (per-range checks in analysis/pass-002/; summary in analysis/investigation.md). None rejected.
- 664 new annotations: Code Static 174 bytes (L-015 sound stubs, L-016 unreferenced routines/dead blocks;
  reachability unproven); Data Static 7,184 bytes. 39 Static code regions (922 bytes) upgraded to Observed
  from r1-a fetch evidence (artificial-state scenarios).
- L-003 and new gameplay not attempted: no byte gain left; recipe deferred (scenarios.json entry).
- Checkpoint pass-002: maps/pass-002.json (sha256 241c639d...fe56cd), generated/pass-002,
  analysis/pass-002-verification.json: ok=true, byte_identical=true. map.validate ok.

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

Totals: Code 44,150 (Observed 18,665; Static 25,485); Data 480,154 (header 16, CHR 262,144, PRG 217,994);
Unknown 0. Per-bank table: analysis/pass-002/counts.txt and analysis/handoffs/round-2-disassembly.md.
Status: classification complete; overall completion still requires commentary of the new regions and
coordinator acceptance (not claimed here). Toolkit: no new issues; TK-001..TK-005 unchanged
(analysis/toolkit-issues.md).
- Round 2 / disassembly (pass-002) — DONE. Handoff analysis/handoffs/round-2-disassembly.md.
- Round 2 / disassembly (pass-002) — DONE. Consumed L-011,L-012,L-014..L-020 (all verified). Checkpoint pass-002 byte_identical=true.
  ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown). Printed to user. Handoff analysis/handoffs/round-2-disassembly.md.
- Round 2 / phase: commentary (+ final editorial audit since all bytes classified) — STARTED. Round-1 commentary must be preserved under analysis/round-1/. Handoff expected analysis/handoffs/round-2-commentary.md.
- Round 2 / commentary — DONE. Round-1 commentary preserved at analysis/round-1/commentary/. All 3059 entries reviewed (2395 carried, 664 new); 447 auto-summary routines now explained; verify ok byte_identical game.asm sha256 e67f9d98…d651a2. Lead L-021 (label only). Handoff analysis/handoffs/round-2-commentary.md.
- Round 2 / redirect — not run as a classification search: 0 unknown bytes remain, so per goal.md the next step is final editorial audit/acceptance and byte-identical verification.
- Final acceptance (editorial audit) — STARTED. Handoff expected analysis/handoffs/final-acceptance.md.
- Final acceptance — DONE. commentary.py audit ok=true (3059 entries / 1294 units reviewed, editorial_audit reviewed); verify byte_identical, game.asm sha256 a2c1cdec…1045a1; maps/current.json == pass-002 and validates. TK-006 logged. Handoff analysis/handoffs/final-acceptance.md.

## Terminal handoff (coordinator, 2026-12-09)

- Workflow reached whole-ROM classification + final editorial audit: ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).
- Final checkpoint: pass-002 (maps/pass-002.json, generated/pass-002, analysis/pass-002-verification.json byte_identical=true). Commentary: commentary/source (verify byte_identical), commentary/reading-after.asm, commentary/editorial-audit.md.
- Reachability caveats: 26 KB of code is structure-only static; 39 regions "Observed" only under RAM-patched scenarios; L-015/L-016 uncalled code classified on structure. Semantic uncertainties: commentary/uncertainties.md.
- Toolkit findings: TK-001..TK-006 in analysis/toolkit-issues.md (none blocking).
- Archive document selection: archive-options.json (not executed; no archive/cleanup performed). Disposable scratch: scratch/ (incl. scratch/final-acceptance-backup).
