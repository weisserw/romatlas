# Disassembly progress

Game identified locally: Hook (NES, MMC1, 128K PRG + 128K CHR); in-ROM area-name strings
(neverland, pirate forest, the lagoon, ...) support this. Version details to be confirmed
in analysis/gameplay.md.

## Coordinator ledger
- Round 1, phase 1 disassembly: STARTED 2026-12-17. Input checkpoint: none (baseline not yet run).
- Round 1, phase 1 disassembly: FINISHED 2026-12-17. Output checkpoint: pass-001-final. Handoff: handoffs/round-1-disassembly.md

## Pass 1 (round 1, disassembly)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

| Area | Size | Classified | Unknown | Code | Data | Text | Image | Padding |
|---|---|---|---|---|---|---|---|---|
| Header | 16 | 16 | 0 | 0 | 16 | 0 | 0 | 0 |
| PRG bank 0 | 16384 | 16384 | 0 | 4271 | 2454 | 21 | 7168 | 2470 |
| PRG bank 1 | 16384 | 16384 | 0 | 5744 | 3693 | 0 | 0 | 6947 |
| PRG bank 2 | 16384 | 16384 | 0 | 5552 | 6593 | 0 | 2048 | 2191 |
| PRG bank 3 | 16384 | 16384 | 0 | 10415 | 5053 | 0 | 0 | 916 |
| PRG bank 4 | 16384 | 16384 | 0 | 149 | 3355 | 0 | 11552 | 1328 |
| PRG bank 5 | 16384 | 16384 | 0 | 703 | 4168 | 0 | 9504 | 2009 |
| PRG bank 6 | 16384 | 16384 | 0 | 3240 | 8268 | 3085 | 0 | 1791 |
| PRG bank 7 | 16384 | 16384 | 0 | 12160 | 2823 | 12 | 0 | 1389 |
| CHR ROM (32 x 4 KiB) | 131072 | 131072 | 0 | 0 | 0 | 0 | 131072 | 0 |

Regions: 1738. Code 42234 bytes.
Generic blocks: 11643 bytes of unused bank space classified as generic Data (sparse random bits over
alternating $00/$FF 256-byte pages) plus 19041 bytes of uniform runs (Padding). The remaining bytes
have a specific role with a consumer, pointer or record format named in the region evidence.

Evidence (reproducible from `analysis/tools/`):
- `jt.py`, `trace.py`: bank-aware static trace; every indirect jump resolved, no overlaps, no bad opcodes.
- `build_map.py`: the complete region list with consumers and extents. `load_map.py` validates and saves it.
- `check_evidence.py`: every consumer address cited in data evidence is a traced instruction start.
- `sound.py`: all sound sequences/order lists decoded end to end.
- `coverage.json`: observed opcode fetches, 6109 distinct instruction starts in unpatched runs,
  11134 including RAM-patched runs. All lie inside Code regions. Tracing sampled 1 frame in 25 in
  most runs, so absence from this set means little.
- Execution coverage is separate from classification: 153 of 505 code regions have no observed fetch
  and rest on static evidence only (provenance Static).

Verification: server map.validate ok; `run.py checkpoint pass-001-final` byte_identical=True, ok=True
(report `pass-001-final-verification.json`). `pass-001` is an earlier checkpoint with the same boundaries and
two incorrect evidence strings; use `pass-001-final`.

Lead outcomes: no leads existed at the start; three optional follow-ups recorded in leads.json.
Toolkit: no toolkit issues found.

## Coordinator ledger (continued)
- Round 1, phase 1 disassembly: DONE. Output checkpoint pass-001-final (map sha256 fb80f32a...), verified byte-identical; coordinator confirmed the map partitions all 262160 bytes. Handoff: handoffs/round-1-disassembly.md. Leads produced: L1-L3.
- Round 1, phase 2 commentary: STARTED. Input checkpoint pass-001-final. Handoff to write: handoffs/round-1-commentary.md.
- Round 1, phase 2 commentary: first pass returned (1738/1738 reviewed, byte-identical). Coordinator sampling found raw immediates with known roles and 79/100 long routines without inner notes; same phase RESUMED to close both. Not yet accepted.
- Round 1, phase 2 commentary: DONE and accepted by coordinator (1738/1738 regions, 505/505 code regions; byte-identical; sampled for quality). Handoff: handoffs/round-1-commentary.md.
- Round 1, phase 3 redirect: STARTED. Input pass-001-final + current commentary. Attempt dir: analysis/redirect/r1-behavior-and-evidence/. Handoff to write: handoffs/round-1-redirect.md.

## Round 1, phase 3 redirect (worker report)

Attempt: redirect/r1-behavior-and-evidence. Input: pass-001-final. ROM classification stays 100.00% (262160 / 262160, 0 unknown); the map,
state and commentary were not edited.

- Method: a separate NES simulator with full fetch and read accounting, checked against the toolkit emulator on three runs (2016, 8954 and 17286 frames, all 2048 RAM bytes equal).
- Coverage: 16203 of 18763 instruction starts fetched unpatched (was 6109), 17386 with patched runs (was 11134). Code regions never fetched: 25 of 505 (was 153).
- Map: one boundary correction proposed (R1-L4). Commentary: one wrong statement and a list of smaller changes (R1-L5).
- Milestones unpatched: node 19 cleared, seven flights, Rufio, Hook with ending, player 2 turn. Patched: name entry, exit sequence on foot, plank scene. Not reached: an on-foot stage cleared by play.
- Leads: L1 and L2 verified, L3 rejected; R1-L4 and R1-L5 ready; R1-L6 open, low priority.
- Handoff: handoffs/round-1-redirect.md
- Round 1, phase 3 redirect: DONE, accepted. Handoff: handoffs/round-1-redirect.md. Produced R1-L4 (map split, ready), R1-L5 (comment corrections, ready), R1-L6 (optional milestone, open). Consumed L1, L2 (verified), L3 (rejected).
- Round 2, phase 1 disassembly: STARTED. Consumes R1-L4. Input checkpoint pass-001-final.

## Pass 2 (round 2, disassembly)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Input pass-001-final, output pass-002-final (map sha256 dae5f35f...). 1740 regions, next ID 1741.
- Lead R1-L4 verified and applied: UnusedNoise7_12 is now 256 bytes of noise, 32 bytes of $FF padding and the soft reset's write target at 7:FC20.
- Per bank, classified / unknown: header 16 / 0; PRG banks 0-7 16384 / 0 each; CHR 131072 / 0.
  Only bank 7 changed type totals: Data 2823 -> 2791, Padding 1389 -> 1421. All Padding: 19041 -> 19073 bytes.
- Verification: map.validate ok; `run.py checkpoint pass-002-final` byte_identical=True, ok=True (report `pass-002-final-verification.json`).
  `pass-002` has the same boundaries but one wrong statement in the evidence of SoftResetWriteTarget ("every" isolated byte differs by one bit;
  one differs by two). Use `pass-002-final`.
- No new play; gameplay coverage is that of the round 1 redirect.
- Toolkit: no toolkit issues found (analysis/toolkit-issues.md).
- Handoff: handoffs/round-2-disassembly.md
- Round 2, phase 1 disassembly: DONE. Output checkpoint pass-002-final (map sha256 dae5f35f..., 1740 regions, 100.00%, 0 unknown). R1-L4 verified. Handoff: handoffs/round-2-disassembly.md. (pass-002 superseded: one wrong evidence sentence.)
- Round 2, phase 2 commentary: STARTED. Consumes R1-L5. Handoff to write: handoffs/round-2-commentary.md.

## Pass 2 (round 2, commentary)

ROM classification stays 100.00% (262160 / 262160 bytes; 0 unknown). Input and baseline: pass-002-final.

- 1740 / 1740 regions and 505 / 505 code regions reviewed. Round 1 commentary kept in round-1/commentary/.
- Lead R1-L5 applied in full. Editorial reading done; findings in ../commentary/editorial-audit.md.
- `commentary.py verify` and `audit` ok, byte-identical, editorial_audit reviewed.
- New static finding: UpdateAnvil 3:A5F6 writes the player's X high byte to the anvil's slot; no effect with the placed anvils.
- Open leads: R1-L6 (optional milestone). Toolkit: no issues found.
- Handoff: handoffs/round-2-commentary.md

## Coordinator ledger (final)
- Round 2, phase 2 commentary: DONE. R1-L5 verified. `commentary.py audit` re-run by the coordinator: ok, byte-identical.
- TERMINAL: whole-ROM complete. ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
  No ready leads; R1-L6 is optional. Final handoff: handoffs/final.md. archive-options.json written; archive not run.
