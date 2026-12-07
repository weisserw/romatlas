# Final coordinator handoff (terminal incomplete)

Status: workflow reached its documented terminal handoff — **justified terminal incomplete**.
This is NOT whole-ROM completion; ROM classification is not complete.

ROM classification: 99.99% (131075 / 131088 bytes classified; 13 bytes unknown).
Per bank unknown: bank 0 = 4, bank 7 = 9, all other banks/header = 0.

## Rounds
| Round | Phase | Outcome | Handoff |
|---|---|---|---|
| 1 | disassembly | 98.65% (1768 unknown); checkpoint maps/pass-001.json, byte-identical | round-1-disassembly.md |
| 1 | commentary | full current-source readability; verified | round-1-commentary.md |
| 1 | redirect | ready leads L-003/L-004/L-006/L-008/L-009 (+1757 B) | round-1-redirect.md |
| 2 | disassembly | 99.99% (13 unknown); checkpoint maps/pass-002.json, byte-identical | round-2-disassembly.md |
| 2 | commentary | full readability on new map; round-1 commentary preserved at analysis/round-1/commentary/ | round-2-commentary.md |
| 2 | redirect | no ready leads; terminal rejection review | round-2-redirect.md |
| final | editorial acceptance | commentary audit ok, byte-identical; editorial_audit reviewed | final-acceptance.md |

## Residual unknowns
- L-010 (11 B): lone unreferenced $60 (RTS) bytes at 0:$8FA2 $9017 $90B2 $A5C9; 7:$C140 $C476 $C689-$C68A $CDA3 $CEB7 $D989.
- L-011 (2 B): 7:$C261-$C262, one unreferenced LDA #imm between a JMP and the next routine.

## Coordinator rejection-review assessment
Inspected the compact rejection review (round-2-redirect.md) and evidence-policy.md. The review
separates measured negatives (whole-ROM static reference scans incl. RTS-trick T-1, lo/hi pairs,
split tables, RAM code; runtime fetch coverage in all visited states S01-S15) from the untested
alternative (unreachable leftover code vs data). The policy explicitly says an unreferenced return
opcode lacks sufficient structure on its own and requires retaining Unknown where code-vs-data is
materially ambiguous; $60/$A9 bytes are valid instructions, so "visibly non-instruction" generic
data is not supported either. Counterexample scope is stated correctly (runtime negatives do not
prove non-use). No corrected inference or discriminating test was identified; the only remaining
runtime avenue (natural traced full game, S14, ~2 h) is not tied to any residual. Accepted as
terminal incomplete. Reopen only with a reference/fetch/read of a residual byte or toolchain/source evidence.

## Verification / artifacts
- Map: maps/current.json = maps/pass-002.json; analysis/pass-002-verification.json (byte-identical).
- Commentary: commentary/source/game.asm, commentary/reading-after.asm, commentary/verification.json,
  commentary/audit-result.json (ok, byte_identical), commentary/editorial-audit.md, commentary/review.json.
- Leads: analysis/leads.json; scenarios: analysis/scenarios.json; toolkit issues: analysis/toolkit-issues.md (TK-001..TK-004).
- Not produced: analysis/current-audit.json, analysis/annotations.json (no supported NES export command).
- archive-options.json: document selection for scripts/archive.py (archive not executed).

## Archive document selection (archive-options.json)
Selected (final conclusions/handoffs): all round-1/round-2/final handoffs in analysis/handoffs/ and the
redirect research notes analysis/redirect/r1-a1/notes.md, r2-a1/notes.md (decisive evidence for the
accepted leads and the terminal rejection review). Core files (progress, investigation, gameplay,
commentary progress/uncertainties/editorial-audit) are already in archive.py's FINAL list.
Omitted as scratch/superseded: analysis/round-1/commentary/{AGENTS,prompt,workflow}.md (copies of
toolkit instructions) and {progress,uncertainties}.md (round-1 commentary records superseded by the
carried-forward current commentary; the files remain in the workspace, nothing deleted).
