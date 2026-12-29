# Disassembly progress

## Round 1, disassembly pass (complete)

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

The rounded figure hides one unknown byte: file offset 0x3C254 (page 15, CPU $C244, a lone `60`). It is not a completion claim for commentary or readability.

Checkpoints: `pass-001-final` (current; map sha256 4d397a15e38c891710b6d581ae5ae0131ce0ef17d29cbe3443e0922649a7e768) and `pass-001` (same boundaries, three evidence texts and one label older). Both validate, generate and rebuild byte-identically: [report](pass-001-final-verification.json). `maps/current.json` equals `pass-001-final`.

Counts per 16 KiB PRG page (page n = 8 KiB banks 2n, 2n+1; "Data" includes the interpreted bytecode):

| page | Code | Data | Text | Image | Padding | unknown |
|---|---|---|---|---|---|---|
| header | 0 | 16 | 0 | 0 | 0 | 0 |
| 0 | 183 | 13406 | 1707 | 0 | 1088 | 0 |
| 1 | 485 | 14578 | 1307 | 0 | 14 | 0 |
| 2 | 177 | 10059 | 5852 | 0 | 296 | 0 |
| 3 | 243 | 10234 | 1087 | 1872 | 2948 | 0 |
| 4 | 3 | 1 | 0 | 15328 | 1052 | 0 |
| 5 | 3 | 1 | 0 | 16128 | 252 | 0 |
| 6 | 3 | 3241 | 0 | 12480 | 660 | 0 |
| 7 | 3 | 2439 | 0 | 13872 | 70 | 0 |
| 8 | 3 | 1729 | 0 | 8944 | 5708 | 0 |
| 9 | 3 | 11793 | 0 | 1984 | 2604 | 0 |
| 10 | 12 | 4148 | 0 | 10816 | 1408 | 0 |
| 11 | 3 | 3817 | 0 | 11344 | 1220 | 0 |
| 12 | 75 | 6180 | 241 | 5712 | 4176 | 0 |
| 13 | 1292 | 4199 | 0 | 0 | 10893 | 0 |
| 14 | 6 | 12359 | 150 | 256 | 3613 | 0 |
| 15 | 5773 | 9834 | 281 | 48 | 447 | 1 |
| total | 8267 | 108034 | 10625 | 98784 | 36449 | 1 |

All regions have Static provenance. Runtime observations are recorded separately in [scenarios.json](scenarios.json) and in the checks below.

| check | result |
|---|---|
| `r1vm.py stats` | 468 procedures, 55,309 bytes, no invalid opcode, no overlapping decode |
| `r1native.py` | no invalid opcode or overlap in native traversal |
| `r1check.py` ([log](evidence/r1-vm-fetch-check.txt)) | 23,307 live interpreter fetches, 1,009 distinct, all at statically decoded opcode starts |
| `r1cov.py 60` on five snapshots | 1,566 distinct executed ROM opcodes, all inside Code regions; 200 of 799 code regions touched |

## Commentary, round 1

Complete for the whole ROM. The map did not change, so the table above still holds. All 468 bytecode procedures and 331 native routines are explained in [the source](../commentary/source/game.asm), and the rebuild is byte-identical. The final editorial audit is pending. See [commentary/progress.md](../commentary/progress.md) and [the handoff](handoffs/round-1-commentary.md).

Leads are in [leads.json](leads.json), details in [investigation.md](investigation.md), toolkit findings in [toolkit-issues.md](toolkit-issues.md).

## Redirect, round 1 (complete)

ROM classification unchanged: 100.00% (262159 / 262160 bytes classified; 1 byte unknown). One proposal: 0x3C254 as Code, for review by disassembly. Attempt `redirect/r1-a01`: [findings](redirect/r1-a01/findings.md), [rejection review](redirect/r1-a01/rejection-review.md), [handoff](handoffs/round-1-redirect.md).

Next: disassembly reviews the byte and carries names into the map; commentary applies the listed corrections; then the final editorial audit.

## Round 2, disassembly (complete)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Checkpoint `pass-002`, from `pass-001-final`. Valid and byte-identical: [report](pass-002-verification.json). Map sha256 c70105c831377276f64940cf1e700e9edb2ed8c7327401663738180a473645ae. `analysis/state.json` and `maps/current.json` are identical to it.
- 0x3C254 accepted as Code, Static, 0.75, no reachability claim: [review with the strongest objection](evidence/r2-byte-review.md).
- Page 15 now has 5,774 Code bytes and no unknown byte; the total is 8,268 Code. All other counts in the round 1 table are unchanged. Current table: [investigation.md](investigation.md).
- 1,166 labels changed to the final source names. For the 2,821 older regions, everything except the label is unchanged, checked by `r2apply.py`.
- Sample review of the older classification: no correction needed.
- No gameplay was replayed. No new toolkit issues; TK-1 to TK-3 stand ([toolkit-issues.md](toolkit-issues.md)).

Full classification is not completion of the project: commentary corrections and the final editorial audit are open. [Handoff](handoffs/round-2-disassembly.md).

## Round 2, commentary with final editorial acceptance (complete)

ROM classification unchanged: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown), checkpoint `pass-002`.

- Strict audit and verify passed: 2,822 regions, 800 units, byte-identical. [Audit record](current-audit.json), [editorial review](../commentary/editorial-audit.md).
- The redirect corrections, branch labels, constants and wrong texts are done. Open meanings: [uncertainties.md](../commentary/uncertainties.md).
- No gameplay was run. No leads were added and no new toolkit issues found. [Handoff](handoffs/round-2-commentary.md).

## Coordinator log

- Round 1, disassembly: accepted. Input `baseline`, output `pass-001-final`.
  ROM classification: 100.00% (262159 / 262160 bytes classified; 1 byte unknown, 0x3C254). ROM incomplete.
- Incident: the disassembly worker ran `pkill -f "romatlas serve"` (about 07:25 UTC, 2026-12-28), which
  matches other workspaces, and removed `/tmp/tmp0pyu6rm6` and `/tmp/tmp73kin686`, whose owner is unknown.
  Check: the other batch's job active then (Roundball) later archived byte-identically, and no other job
  log names those directories. No damage found; the directories' contents are unrecoverable.
  Rule for later workers: stop only PIDs you started; delete only files inside this workspace.
- Round 1, commentary: started from `pass-001-final`.
- Round 1, commentary: accepted after a coordinator sample of source and a fresh byte-identical verify. Input `pass-001-final`,
  classification unchanged. Leads produced: R1-L7 to R1-L10. Final editorial audit still pending.
- Round 1, redirect: started (attempt `analysis/redirect/r1-a01/`).
- Round 1, redirect: accepted. Consumed R1-L1 to R1-L10; ready for disassembly: R1-L1 (proposal, needs independent review)
  and R1-L7 (labels). Commentary corrections listed in the handoff. Rejection review inspected by the coordinator:
  scope is sound; whether surroundings suffice for 0x3C254 is left to the round 2 reviewer.
- Round 2, disassembly: started from `pass-001-final`.
- Round 2, disassembly: accepted. Output `pass-002`.
  ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
  0x3C254 is Code by static inference (confidence 0.75, no reachability claim); it is the weakest classification in the map.
- Round 2, commentary with final editorial acceptance: started from `pass-002`.
- Round 2, commentary and final editorial acceptance: accepted; the coordinator repeated the strict audit on `pass-002`.
- Round 2, redirect: not started. Every byte is classified and no ready lead remains, so it would only repeat closed work.
- Terminal handoff: [final coordinator handoff](handoffs/final-coordinator.md).

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
