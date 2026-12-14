# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 interim structural findings

Baseline byte-identical. Local image identifies Gauntlet II. Exact physical sections: header[0,16), PRG[16,131088), CHR[131088,262160). CHR planar graphics classified Image; PRG0–12 data: directory[16,223), packed nibble speech[223,99770), uniform FF tail[99770,106512). Consumer physical1F47A/1F487 writes alternating expanded nibbles to $4011; stream $D1/$D2 and directory $8000+3*selector with bank byte. Evidence: round01/dac-decode.json, packed-data-inspection.json. Directory record extent follows first encoded sample offset00CF; original selector domain and sample names not claimed. Generic FF tail role needs no generator/fill-purpose proof.

Observed startup and connected static control-flow support3613 code bytes and hardware vectors6. Static traversal stops unknown bank-changing calls/stores and uses effective slot banks. Natural gameplay: frame643–823 level1 Warrior; movement/attack/magic explored and shots visible. Later-stage selectors46/52=1 match external RAM guide and local stage-loader semantics.

Rejected routes (no retry unchanged): direct PC C238 lacked return stack and froze; $16/$17 overwrite did not transition; NMI callback0482 overwrite repeatedly restarted stage loader and blackened display. Corrected inference: game uses task records, not direct main-PC entry. FD99/FE45 consume inline task-entry word; active task0 saved continuation at0544/0574=C336, status05A4=80, delay0604=9. New bounded experiment restores gameplay snapshot, sets46=20,52=19 and task0 continuation C237 (RTS-style before target C238), delay0604=0. Preserves existing scheduler/NMI contracts. See task-helper-decode.json and task-stage20 results. This is artificial progression, not natural reachability.


## Round 1 disassembly final

ROM classification: 93.60% (245378 / 262160 bytes classified; 16782 bytes unknown).

Incomplete. Current checkpoint: maps/round01-disassembly-c.json, generated/round01-disassembly-c, analysis/round01-disassembly-c-verification.json. map.validate passed; generation and fresh assembly verification byte-identical. Input SHA256 unchanged. Earlier checkpoints a/b preserved. Map SHA256 4bd6405a0a601c2a3c7d0f8e9c44b5442662ae2460a1a540714682465bb8a31c.

| PRG bank | Code | Data | Classified | Unknown |
|---:|---:|---:|---:|---:|
| 0 | 0 | 8192 | 8192 | 0 |
| 1 | 0 | 8192 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 0 | 8192 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 0 | 8192 | 8192 | 0 |
| 12 | 0 | 8192 | 8192 | 0 |
| 13 | 2235 | 0 | 2235 | 5957 |
| 14 | 2220 | 0 | 2220 | 5972 |
| 15 | 3333 | 6 | 3339 | 4853 |

Header16 Data; each CHR bank0–15 has8192 Image bytes classified and0 unknown (131072 total). Unique classification totals: {"Code": 7788, "Data": 106518, "Image": 131072, "Text": 0, "Padding": 0, "Unknown": 0}. All regions have evidence annotations; full routine/variable readability is pending commentary. Execution coverage is separate: natural startup+level1 trace recorded4060 unique instruction starts /6295 contexts, zero aggregate drops; detail discarded intentionally, not execution loss. See gameplay-trace.json. Later artificial traces are separate, never natural reachability.

Static code batches:3613 startup-connected bytes,2169 additional connected gameplay slices,2006 level-initializer/scheduler slices. Candidates checked with explicit CPU slots, no overlapping instruction conflicts, no KIL/BRK/unofficial anomalies in final review. Data barriers preserved. No claims of full hardware/game compatibility.

Progression contract research produced useful scheduler understanding: FD99/FE45 consumes inline task entry; FDED stores exact next PC into0544/0574 indexed task slots. Corrected task0 entry=C238 (not C237), delay05D4=0. RAM46 selects map,52/53 display level. Corrected stage20 test changed display20 and map output; subsequent combat and later100 experiment recorded separately. Failed earlier approaches remain preserved in investigation/scenarios.

Stop single disassembly pass at this supported batch; remaining unknowns PRG13–15 need focused inline-text/table/control-flow investigation. Ready leads in leads.json preserve exact continuation; redirect must assess remaining progression and code/data consumers, not repeat rejected contracts unchanged.

Toolkit report: [analysis/toolkit-issues.md](toolkit-issues.md): no toolkit issues found. Persistent tool-host session termination worked around with fresh bounded servers and durable snapshot import; no toolkit change or compatibility claim. Disk/scratch checked at final handoff, ample space; durable snapshots/captures stay local.

Corrected task entry succeeded partially: exact continuationC238 and delay05D4=0 produces visibly changed LEVEL20; combat then later selector100/display99 shows magenta map with active player/projectile. No unsupported claim of logical stage100 or natural reachability. Missing facts now map-selector normalization, complete map-dependent initialization, and dragon routing; concrete redirect leads retain these. This is an ordinary easy-gain pass handoff, not terminal rejection/exhaustion review. Final review files contain cumulative second code proposal (2006 bytes); first accepted2169-byte batch remains in checkpointb and internal map with evidence annotations.

## Round 2 disassembly complete — incomplete ROM

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Independent review accepted16778 new bytes:8855 Code,547 inline Text/Data,7376 other Data; also corrected32768 existing CHR Image bytes to Data, zero net gain. See [review](round02/review.md), fresh [mechanical checks](round02/independent-check.json), [consumer decodes](round02/contract-review.txt), independent [container extents](round02/container-check.json). All275 proposals accepted only after role/contract/physical-boundary inspection. Structural Code remains Static; no natural reachability inferred from selector pointers, artificial RAM or legal decoding alone.

Checkpoint [round02-disassembly-b](round02-disassembly-b-verification.json): map.validate passed; configured release generated fresh source and verification returned ok=true,byte_identical=true. Map SHA256 `748bd32ff8eaf2b9c069e2c96378be447f8674d83775de0422d3094d4b34bf99`. Input SHA256 unchanged `4143483afe79c9f2b8acd8f85e3a5e9e62ff244af5e59e7aefe5ab8faf5f5c2b`. Internal state/export saved;278 annotation results plus preserved image-region edit. Round02-disassembly-a is an unchanged-input checkpoint produced after a rejected annotation attempt; preserved for history and not the final result. Missing id/duplicate label attempts were rejected without saved state change; create usesid0 and split labels use unique physical-offset suffixes. No toolkit defect inferred.

| Space/bank | Code | Data incl. Text | Image | Classified | Unknown |
|---|---:|---:|---:|---:|---:|
| PRG0 | 0 | 8192 | 0 | 8192 | 0 |
| PRG1 | 0 | 8192 | 0 | 8192 | 0 |
| PRG2 | 0 | 8192 | 0 | 8192 | 0 |
| PRG3 | 0 | 8192 | 0 | 8192 | 0 |
| PRG4 | 0 | 8192 | 0 | 8192 | 0 |
| PRG5 | 0 | 8192 | 0 | 8192 | 0 |
| PRG6 | 0 | 8192 | 0 | 8192 | 0 |
| PRG7 | 0 | 8192 | 0 | 8192 | 0 |
| PRG8 | 0 | 8192 | 0 | 8192 | 0 |
| PRG9 | 0 | 8192 | 0 | 8192 | 0 |
| PRG10 | 0 | 8192 | 0 | 8192 | 0 |
| PRG11 | 0 | 8192 | 0 | 8192 | 0 |
| PRG12 | 0 | 8192 | 0 | 8192 | 0 |
| PRG13 | 2661 | 5531 | 0 | 8192 | 0 |
| PRG14 | 6330 | 1859 | 0 | 8189 | 3 |
| PRG15 | 7652 | 539 | 0 | 8191 | 1 |
| CHR0 | 0 | 0 | 8192 | 8192 | 0 |
| CHR1 | 0 | 0 | 8192 | 8192 | 0 |
| CHR2 | 0 | 0 | 8192 | 8192 | 0 |
| CHR3 | 0 | 0 | 8192 | 8192 | 0 |
| CHR4 | 0 | 0 | 8192 | 8192 | 0 |
| CHR5 | 0 | 0 | 8192 | 8192 | 0 |
| CHR6 | 0 | 0 | 8192 | 8192 | 0 |
| CHR7 | 0 | 0 | 8192 | 8192 | 0 |
| CHR8 | 0 | 0 | 8192 | 8192 | 0 |
| CHR9 | 0 | 0 | 8192 | 8192 | 0 |
| CHR10 | 0 | 0 | 8192 | 8192 | 0 |
| CHR11 | 0 | 0 | 8192 | 8192 | 0 |
| CHR12 | 0 | 8192 | 0 | 8192 | 0 |
| CHR13 | 0 | 8192 | 0 | 8192 | 0 |
| CHR14 | 0 | 8192 | 0 | 8192 | 0 |
| CHR15 | 0 | 8192 | 0 | 8192 | 0 |

Header16 Data. Exact role totals `{"Data": 146799, "Image": 98304, "Code": 16643, "Text": 410}`. 597/597 regions have evidence. Counts treat Text as Data in bank table. Explicit Unknown and raw export gaps count0 classified.

Residuals: physical122429..122431 (bank14 CPUDE2D..DE2F,A61660) and128836 (bank15 CPUF734,60). Reviewed localized alternative interpretations in review.md: tiny complete restore/return and return stubs lack incoming contract or comparable discriminating semantics; neither presumed Code nor presumed Data. No forcing completion. This is a one-pass easy-gain stop and handoff to commentary/redirect, not terminal exhaustion.

Saved natural level1 and artificial paired-actor/treasure/secret evidence reused; no unchanged replay. Full progression checklist retained in scenarios.json. Source of corrected semantics: redirect findings/reserved-results, actual requests73..76 and6402 permutation; gameplay.md now explicitly withdraws earlier46-only logical stage identities while retaining captures. Ending remains unobserved; ordinary progression wraps requests>=103 to6, reserved rooms separate. No new runtime coverage claimed. Prior natural execution4060 unique instruction starts/6295 contexts remains separate from artificial observations; full current-source readability and final editorial gates pending after newly generated source. Prior commentary untouched.

Lead outcomes: R01-STAGE-CONTRACT verified (correct request/scheduler contract); R01-GAMEPLAY-CODE verified (static combined paths); R01-PRG13-15-DATA verified; R01-CHR-STAGE-CONTAINER verified (retyped). R01-AMBIGUOUS-RETURN-STUBS remains blocked pending independent entry/role evidence, not a universal live-caller prerequisite. No other actionable connected continuation remains outside classified batch; redirect can assess residual reasoning without unchanged arbitrary-PC experiments.

Toolkit report: [toolkit-issues.md](toolkit-issues.md): no toolkit issues found. Disk24GiB free; scratch160KiB. All source, captures and state local. No toolkit modification, publication, archive or deletion.

Round2 redirect r02-20261213-contract-review: exact4-byte complement independently refreshed; localized static I/O/stack, renderer/reset exits and same-ROM idiom controls reviewed. No proposal or useful revised experiment survives; retain ambiguous Code/Data status, not presumed dead/data. Evidence and coordinator-required terminal rejection inspection: analysis/redirect/r02-20261213-contract-review/rejection-review.md; compact handoff analysis/handoff-round02-redirect.md. Current checkpoint unchanged.
