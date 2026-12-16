# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly evidence and frontier

ROM classification: 21.78% (35680 / 163856 bytes classified; 128176 bytes unknown).

Incomplete phase, nonterminal. Input: empty classifications/leads; verified baseline established once. Output: analysis/state.json, maps/current.json, exact checkpoint maps/pass-001-connected.json, generated/pass-001-connected, analysis/pass-001-connected-verification.json (byte_identical=true; map SHA-256 3737ba6730484f4d1acb9c8a743f86b235ff5a42369ce6e33b238b6c01755fa2). Validation passed; ROM identity unchanged. 58 regions, all have structural evidence; 1122 code bytes, 32768 CHR image bytes, 1790 other data bytes. Execution coverage unavailable/zero observed fetches; no natural reachability claimed. Current-source commentary remains for the next phase.

Handoff: [round-001/HANDOFF.md](disassembly/round-001/HANDOFF.md). Unknown complement/counts and RPC evidence are linked there. No incoming leads; bounded startup and bank1 display-clear route verified statically. Three concrete new redirect leads ready: R1-BANK1-Y10, R1-BANK3-Y4, R1-NMI-DISPATCH. Further banked consumers/stack contracts require redirect investigation; not terminal exhaustion.

Toolkit report: [toolkit-issues.md](toolkit-issues.md), NES-001 (one documented missing feature, mapper66 runtime; runtime work blocked, static work possible; no confirmed/suspected bugs). All progression/shortcut milestones unavailable; scenarios.json records failure. Earlier empty pass-001 checkpoint is retained as superseded fidelity-only history; pass-001-classified is also superseded by connected.

| Physical bank | Code | Data/image | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 00 | 658 | 12 | 7522 |
| PRG 01 | 0 | 0 | 8192 |
| PRG 02 | 0 | 0 | 8192 |
| PRG 03 | 88 | 206 | 7898 |
| PRG 04 | 100 | 0 | 8092 |
| PRG 05 | 0 | 0 | 8192 |
| PRG 06 | 0 | 0 | 8192 |
| PRG 07 | 92 | 225 | 7875 |
| PRG 08 | 0 | 0 | 8192 |
| PRG 09 | 0 | 0 | 8192 |
| PRG 10 | 0 | 0 | 8192 |
| PRG 11 | 92 | 22 | 8078 |
| PRG 12 | 0 | 0 | 8192 |
| PRG 13 | 0 | 138 | 8054 |
| PRG 14 | 0 | 0 | 8192 |
| PRG 15 | 92 | 1171 | 6929 |
| CHR 0 | 0 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 0 |

## Coordinator round 2 — disassembly output

ROM classification: 31.84% (52177 / 163856 bytes classified; 111679 bytes unknown).

Incomplete, nonterminal. Input pass-001-connected (35680classified/128176unknown) and R1-CONNECTED-BATCH; independently accepted all16497 proposed unique bytes (9087Code+7410Data) in100 merged unknown ranges. Output analysis/state.json, maps/current.json, maps/pass-002-reviewed.json, generated/pass-002-reviewed and analysis/pass-002-reviewed-verification.json. Byte-identical rebuild and map validation passed. Map SHA256 105ac5cc9aa2e56e8fd6b1f165fd28f884bf7f7229fad7ea379d71cd5a4f7e32. Total200 regions:10209Code,9200Data,32768Image. All Static; runtime fetch coverage unavailable and natural reachability unresolved.

Lead R1-CONNECTED-BATCH verified; prior three research IDs retain history. No rejected subsets of the corrected final batch; historical mixed-pointer roots, type31 frame inference and $9152 fallthrough remain excluded. Structural review covers bank-return contracts, actor31 boundary, forced branch, full ASL stage capacity, PPU/audio/background consumers and generic sprite/envelope data. REVIEW.md records exact evidence and limits; fresh-decodes.json independently verifies all4218 candidate instructions. Remaining selector/layout questions go to redirect after commentary; no global exhaustion claim.

Toolkit report: [toolkit-issues.md](toolkit-issues.md), NES-001 documented mapper66 runtime missing feature; no new toolkit issues. Runtime/scenarios unchanged and unavailable; no repeat. Initial Data execution-view rejection was corrected API usage before saved map changed. Incidental pass-002-connected retains unchanged baseline and is superseded fidelity-only history. Existing commentary untouched for next phase. ROM identity unchanged; no toolkit edits, publication/archive/deletion/commit.

| Physical bank | Code | Data/image | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 3597 | 118 | 3715 | 4477 |
| PRG 01 | 70 | 0 | 70 | 8122 |
| PRG 02 | 0 | 0 | 0 | 8192 |
| PRG 03 | 155 | 206 | 361 | 7831 |
| PRG 04 | 109 | 0 | 109 | 8083 |
| PRG 05 | 0 | 0 | 0 | 8192 |
| PRG 06 | 0 | 0 | 0 | 8192 |
| PRG 07 | 179 | 491 | 670 | 7522 |
| PRG 08 | 402 | 1725 | 2127 | 6065 |
| PRG 09 | 0 | 2697 | 2697 | 5495 |
| PRG 10 | 1736 | 84 | 1820 | 6372 |
| PRG 11 | 2364 | 416 | 2780 | 5412 |
| PRG 12 | 1400 | 1193 | 2593 | 5599 |
| PRG 13 | 105 | 1083 | 1188 | 7004 |
| PRG 14 | 0 | 0 | 0 | 8192 |
| PRG 15 | 92 | 1171 | 1263 | 6929 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |

Compact handoff: analysis/disassembly/round-002/HANDOFF.md; counts.json and unknown.json preserve exact internal-map complement.

## Round3 disassembly output

ROM classification: 100.00% (163851 / 163856 bytes classified; 5 bytes unknown).

Incomplete: rounded100.00% does not establish completion; five bytes remain materially ambiguous in four intervals. Accepted R2-STRUCTURAL-BATCH in full:111674 new bytes (35237Code+76437Data),384 merged unknown ranges, plus18 existing Data bytes corrected toCode at page3$9419..$942A after splitting old envelope prefix. Total585regions: 45464Code, 85619Data, 32768Image. All classified regions retain structural evidence and Static provenance.

Input pass-002-reviewed SHA105ac5cc9aa2e56e8fd6b1f165fd28f884bf7f7229fad7ea379d71cd5a4f7e32. Output analysis/state.json, maps/current.json, maps/pass-003-reviewed.json SHA5bce75f2ccd9d40874b60908a42454b3d0199aae21694d728893fbd0fa16ea47, generated/pass-003-reviewed. analysis/pass-003-reviewed-verification.json confirms byte_identical=true; map validation passed. Independent review: analysis/disassembly/round-003/REVIEW.md, review-summary.json, fresh-decodes.json (16562candidate+6correction instructions in179groups), annotation-rpc.json and integrity.json.293pattern chunks and exact small/record/stream/frame backing checked; zero conflicts. Role evidence includes finite dispatch and field/consumer protocols, all67 own-entry structural groups and explicit stack/bank contracts; decoding alone was not acceptance proof. FDD0 nonlocal fourPLA/RTS accepted on stack effect plus adjacent four-operation/five-byte helper grammar, not an actual caller claim.

Lead R2-STRUCTURAL-BATCH verified. R2-RESIDUAL-FIVE remains blocked for unchanged retries: physical14429(2),34292,85825,92149. Exact counts/complement in counts.json and unknown.json; residual review reused and independently checked consistently against FDD0. No forced generic-data classification of trivial isolated returns; neither missing caller nor absence of execution proves Data. Next separate phase: full new-source commentary, then redirect. Existing commentary source/history unchanged and current-source readability for the newly classified batch is pending; final editorial audit not run.

Execution coverage unavailable/zero observed instruction fetches; natural reachability remains unresolved. NES-001 remains the existing documented missing feature (mapper66 runtime), no new confirmed/suspected bugs or missing features; see [toolkit-issues.md](toolkit-issues.md). Runtime scenarios/progression unchanged and unavailable, no unchanged retry. ROM/configured binary/source unchanged; no toolkit edits, sharing/archive/deletion/commit. Disk27GiB free; cited evidence retained.

| Physical bank | Code | Data/image | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 7072 | 1120 | 8192 | 0 |
| PRG 01 | 6451 | 1739 | 8190 | 2 |
| PRG 02 | 6808 | 1384 | 8192 | 0 |
| PRG 03 | 6736 | 1456 | 8192 | 0 |
| PRG 04 | 3434 | 4757 | 8191 | 1 |
| PRG 05 | 0 | 8192 | 8192 | 0 |
| PRG 06 | 0 | 8192 | 8192 | 0 |
| PRG 07 | 179 | 8013 | 8192 | 0 |
| PRG 08 | 2367 | 5825 | 8192 | 0 |
| PRG 09 | 0 | 8192 | 8192 | 0 |
| PRG 10 | 1736 | 6455 | 8191 | 1 |
| PRG 11 | 2444 | 5747 | 8191 | 1 |
| PRG 12 | 2631 | 5561 | 8192 | 0 |
| PRG 13 | 1596 | 6596 | 8192 | 0 |
| PRG 14 | 0 | 8192 | 8192 | 0 |
| PRG 15 | 4010 | 4182 | 8192 | 0 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |

Compact handoff: analysis/disassembly/round-003/HANDOFF.md.

## User-directed fallback disassembly (round4)

Explicit batch-only authorization accepted after independent internal-state complement check:5physical bytes <=10, exact14429(2),34292,85825,92149. Generic Data/Manual was asserted through supported API, not inferred as Static or Observed. Prior isolated legal-opcode versus literal/padding ambiguities remain; no investigations repeated and no prior rejection superseded by structural evidence. See disassembly/user-fallback-five/fallback.json, coverage.json and HANDOFF.md. All bytes now assigned under fallback,163851Static plus5Manual; fresh byte-identical pass-004-manual-fallback checkpoint verified. Commentary/final audit pending; runtime remains unavailable (NES-001).
