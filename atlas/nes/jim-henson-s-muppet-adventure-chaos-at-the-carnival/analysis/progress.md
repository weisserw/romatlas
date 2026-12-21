# Disassembly progress

Workspace initialized. Baseline and classification had not run before round 1.

## Coordinator log

Coordinator: goal.md (single coordinator prompt). Phase workers run sequentially,
one at a time, each with only its phase prompt + compact handoff.
Phase handoffs: analysis/handoffs/round-<N>-<phase>.md

| Round | Phase | Status | Input checkpoint | Output checkpoint | Verification | Leads consumed/produced | Handoff |
|---|---|---|---|---|---|---|---|
| 1 | disassembly | complete (incomplete ROM, 66.81%) | none (fresh) | pass-001b | byte-identical (analysis/pass-001b-verification.json) | consumed none / produced L001-L006 | analysis/handoffs/round-1-disassembly.md |
| 1 | commentary | complete (resumed after interruption; readability gate met) | pass-001b | pass-001b (commentary source) | byte-identical (commentary/verification.json), reading-after.asm refreshed | consumed none / produced structural questions (notes/*.md) | analysis/handoffs/round-1-commentary.md |
| 1 | redirect | complete: ready batch -> disassembly round 2 | pass-001b | pass-001b (no map change; proposals analysis/redirect/r1-a/proposals-all.json) | maps/state unchanged | consumed L001,L002(corrected),L004,L005,L006 / produced L007-L015 | analysis/handoffs/round-1-redirect.md |
| 2 | disassembly | complete (100.00% classified, 0 unknown; reported to user) | pass-001b | pass-002 | byte-identical (analysis/pass-002-verification.json) | consumed L007-L015 / produced L016,L017 | analysis/handoffs/round-2-disassembly.md |
| 2 | commentary | complete (readability gate met on whole ROM; round-1 commentary preserved in analysis/round-1/) | pass-002 | pass-002 (commentary source) | byte-identical (commentary/verification.json), reading copy refreshed | consumed L017 / produced runtime questions | analysis/handoffs/round-2-commentary.md |
| 2 | redirect | complete: no misclassification; commentary-only corrections then final acceptance | pass-002 | pass-002 (unchanged) | ROM hash checked; 0 boundary/coverage contradictions | consumed L016 (partial), L017 / produced L018 (ready), L019 (deferred, provenance-only) | analysis/handoffs/round-2-redirect.md |
| 2 | final acceptance (commentary corrections + editorial audit) | complete: commentary.py audit ok, byte-identical, editorial_audit reviewed | pass-002 | pass-002 (final) | audit ok=true, byte_identical=true; reading copy refreshed | consumed L018 / L019 deferred (provenance-only) | analysis/handoffs/final-acceptance.md |

## Phase reports

## Round 1 disassembly

ROM classification: 66.81% (87580 / 131088 bytes classified; 43508 bytes unknown).

Status: incomplete. Verification: `python3 run.py checkpoint pass-001b` gave byte_identical=true. The report is analysis/pass-001b-verification.json and the map is maps/pass-001b.json. An intermediate checkpoint, pass-001 (62.52%, analysis/pass-001-verification.json), was also verified.

Baseline created: maps/baseline.json and generated/baseline, verified.

| 8K bank | Size | Code (of which Observed) | Data | Unknown |
|---|---|---|---|---|
| hdr | 16 | 0 (0) | 16 | 0 |
| 0 | 8192 | 1703 (1081) | 3242 | 3247 |
| 1 | 8192 | 13 (0) | 8179 | 0 |
| 2 | 8192 | 118 (114) | 8074 | 0 |
| 3 | 8192 | 13 (0) | 8179 | 0 |
| 4 | 8192 | 3927 (1771) | 92 | 4173 |
| 5 | 8192 | 138 (125) | 6845 | 1209 |
| 6 | 8192 | 3828 (1825) | 792 | 3572 |
| 7 | 8192 | 13 (0) | 4164 | 4015 |
| 8 | 8192 | 3850 (2744) | 982 | 3360 |
| 9 | 8192 | 13 (0) | 4421 | 3758 |
| 10 | 8192 | 4932 (2206) | 8 | 3252 |
| 11 | 8192 | 505 (389) | 3543 | 4144 |
| 12 | 8192 | 3690 (1996) | 83 | 4419 |
| 13 | 8192 | 143 (130) | 5756 | 2293 |
| 14 | 8192 | 742 (629) | 4191 | 3259 |
| 15 | 8192 | 2612 (2292) | 2773 | 2807 |

The totals are 26,240 code bytes, 61,340 data bytes and 43,508 unknown bytes in 795 regions. Execution coverage is a separate metric: 15,302 bytes of the classified code are in Observed-provenance regions.

Evidence and methods are in analysis/investigation.md. Scenarios S1-S8 are in analysis/scenarios.json.

Lead outcomes: no leads existed before this round. It produced L001-L006 (analysis/leads.json): sound data, object handler lists, bank 0 text, stage tables, progression to the bosses and ending, and the river dead end.

Toolkit: see analysis/toolkit-issues.md. TK-001 is a confirmed doc/API bug (discover `budget` vs `max_instructions`). TK-002, TK-003 and TK-004 are missing features: no JSR traversal on MMC1, slow trace aggregation, and no dummy-read flag. None of them blocked the pass.

## Coordinator incidents

- 2026-12-21 round-1 redirect: the worker ran `pkill -f "romatlas serve"`, which matched servers outside this workspace and killed at least one other task's server (/root/romatlas-batch/aa887e0d.../workspace). No files of that task were touched. Rule for later workers: stop only servers you started, by PID.

## Round 2 disassembly

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Status: every physical byte now has an evidence-backed structural classification (Code or Data). The classification contract is met. The ROM is still not "complete" overall, because the commentary/readability gate has not been re-run on pass-002 (lead L017). Execution coverage and commentary review are separate metrics.

Checkpoint: `python3 run.py checkpoint pass-002` gave byte_identical=true. The report is analysis/pass-002-verification.json, the map is maps/pass-002.json (sha256 025508177a36...f55234) and the source is generated/pass-002. The input was pass-001b at 66.81% with 43,508 bytes unknown.

| 8K bank | Size | Code (of which Observed) | Data | Unknown |
|---|---|---|---|---|
| hdr | 16 | 0 (0) | 16 | 0 |
| 0 | 8192 | 1994 (1081) | 6198 | 0 |
| 1 | 8192 | 13 (0) | 8179 | 0 |
| 2 | 8192 | 118 (114) | 8074 | 0 |
| 3 | 8192 | 13 (0) | 8179 | 0 |
| 4 | 8192 | 4468 (1771) | 3724 | 0 |
| 5 | 8192 | 138 (125) | 8054 | 0 |
| 6 | 8192 | 3916 (1825) | 4276 | 0 |
| 7 | 8192 | 13 (0) | 8179 | 0 |
| 8 | 8192 | 5169 (2744) | 3023 | 0 |
| 9 | 8192 | 13 (0) | 8179 | 0 |
| 10 | 8192 | 5486 (2206) | 2706 | 0 |
| 11 | 8192 | 577 (389) | 7615 | 0 |
| 12 | 8192 | 3821 (1996) | 4371 | 0 |
| 13 | 8192 | 143 (130) | 8049 | 0 |
| 14 | 8192 | 826 (629) | 7366 | 0 |
| 15 | 8192 | 3050 (2292) | 5142 | 0 |

Totals:
- 29,758 code bytes, 15,302 of them in Observed-provenance regions;
- 101,330 data bytes;
- 0 unknown bytes;
- 1,426 regions.

Static confidence 0.6 (medium) covers 1,327 bytes in 119 regions:
- stray RTS epilogues;
- unreferenced fragments;
- unread tails;
- the $FF00 filler.

Method (details in analysis/investigation.md "Round 2 disassembly"):
- **Independent re-check of the r1-a batch.** `analysis/disasm-r2/tools/verify_props.py` checked all 573 items. Results:
  - no overlaps;
  - only the 3 intended kind conflicts (FIX-07, CAVE-75 and CAVE-76's region);
  - every Code item tiles with official opcodes, with no BRK, and terminates or falls into code;
  - every branch, JMP and JSR target lands on an instruction start;
  - no executed opcode falls in any Data item.
  - The 6 flagged word lists are pointer-to-list tables or contain a $0000 slot, as their evidence states.
- **Re-derived independently:**
  - the music event format from $D112/$D13D;
  - the FIX-07 consumer at $955D/$9563;
  - the cave sprite-layout chain (49 records to exactly $B230);
  - the menu block-map chain (34 maps) and the space block-map chain (61 maps);
  - the 5 L014 residual RTS contexts.
- **Applied with map.annotate** (`analysis/disasm-r2/tools/apply_batch.py`, log in `analysis/disasm-r2/apply-log.json`):
  - only the unknown sub-gaps of each item were filled, so existing Observed regions inside the river/maze/space items are preserved;
  - region 70976 was trimmed to 70976..71035;
  - the cave Data/Observed shadows at 91664, 91669 and 91675 were removed and replaced by CAVE-75/76;
  - the 5 L014 residuals were added as Code (medium).
  - A pre-apply backup is at analysis/disasm-r2/state-pass-001b-backup.json.
- **Gameplay verification:** 7 bounded traced scenarios, R2-* in analysis/scenarios.json:
  - river, car, space, maze, cave, space last screen and four-key select, 600 or 300 frames each with mixed inputs;
  - 0 executed opcodes outside decoded Code instruction starts of pass-002 (`analysis/disasm-r2/evidence/covcheck-pass-002.json`; the same check passes on the 4 r1-a coverage files);
  - new milestone: the Space Ride stage clear and key award were observed. The run started from the artificial screen-30 snapshot and used natural inputs only.

Lead outcomes:
- L007-L015 were verified and consumed (applied).
- Produced:
  - L016: reachability and semantic questions only, including the maze final key;
  - L017: commentary refresh for pass-002.

Toolkit: see analysis/toolkit-issues.md. There are no new findings this round. One API constraint was observed: NES Data regions must have `views=[]` ("execution views belong to code regions only"). The toolkit rejects such annotations with a clear error, so this was treated as an API rule and not filed as a bug. TK-003 (slow trace) still applies: about 0.4 s per traced frame.

## Terminal handoff (coordinator, 2026-12-21)

- Workflow reached its terminal state: whole-ROM structural classification 100.00% (131088 / 131088 bytes classified; 0 bytes unknown) on checkpoint pass-002 (maps/pass-002.json, analysis/pass-002-verification.json byte_identical=true).
- Commentary: whole-ROM readability complete; L018 corrections applied; `commentary.py audit` passed (ok, byte-identical, 1426 entries / 1722 units reviewed, editorial_audit reviewed). See analysis/handoffs/final-acceptance.md.
- Round-2 redirect found no misclassification (0 boundary/coverage contradictions; 119 medium-confidence regions reviewed and retained). No ready classification leads remain; L019 (marking 86 executed Static code regions Observed) is provenance-only and deferred. Open non-structural questions (natural boss hits, edited-start milestones) are listed in the final-acceptance handoff.
- Gameplay: all four ride keys, final cave, both bosses, ending and credits visited (several via documented RAM edits; see analysis/scenarios.json).
- archive-options.json written (documents / omitted_documents / game). Archive not executed (not authorized in this run).
- Coordinator note: this orchestration's terminal state is not by itself a claim of full hardware/game compatibility.
