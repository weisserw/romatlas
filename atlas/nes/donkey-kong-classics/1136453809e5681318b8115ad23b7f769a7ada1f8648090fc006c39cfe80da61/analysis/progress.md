# Disassembly progress

Round 1 disassembly in progress; phase not completed. Baseline established and byte-identical verified: maps/baseline.json, generated/baseline, analysis/baseline-verification.json. ROM SHA-256 matches workspace.json. Input unchanged.

ROM: rendered title identifies Donkey Kong Classics; mapper 3, 32768-byte fixed PRG and 16384-byte CHR ROM, physical total 49168 bytes. Header 16 bytes. Effective PRG banks [0,1,2,3]. Vectors physical 32778..32783 encode NMI $EE3F, Reset $EDB7, IRQ $EE8C. Reset inspected: vblank waits, PPU disable, stack setup and RAM clear.

Static bounded discovery from these vectors: 12044 candidate starts / 24816 summed instruction bytes, not yet classified. Evidence: analysis/scratch/static-candidates.json and static-references.json. Local false fallthrough at file $75D5 BNE following LDX #$41 reaches an indexed sound-data block $75D7..$75F0 and creates overlaps with real code $75F1 onwards. Must establish data barrier and rediscover before acceptance. Large remainder otherwise predominantly official instructions and coherent calls/branches. Candidate count is not classification.

Runtime rendered title saved analysis/scratch/title.png. Start pressed/released; blank transition state observed at frames 76 and 106; broad gameplay not yet confirmed. Initial all-event and ControlFlow tracing proved expensive; batches now use Instruction aggregates only, bounded frames/time. Persistent scratch bridge process terminated before 180-frame reply; no durable snapshot from that process. Replaying startup in bounded standalone subprocess to export snapshots. All q/r scratch retained. No toolkit issue inferred from process termination.

Disk inspected: 29 GiB free; scratch retained without deletion. No toolkit changes made. Current annotated state absent pending first accepted batch. Next: annotate header/CHR/vector/data barrier, rediscover and inspect; complete representative both-game progression with RAM shortcuts and save state/map/checkpoint.

## Accepted batch checkpoints

pass-001-static: 41,207 classified bytes (24,775 code, 16,432 data/image), 7,961 unknown; maps/pass-001-static.json and analysis/pass-001-static-verification.json verify byte identity. Vector graph corrected by a 26-byte sound-data barrier; no overlapping instruction starts remain.

Second bounded inspection accepted 226 additional static helper/prologue bytes and 7,732 data bytes from indexed display, parameter and sound pools; exact records, meanings and natural callers remain separate. maps/current.json and analysis/state.json saved and validated. Checkpoint pass-001-classified executing.

ROM classification: 99.99% (49165 / 49168 bytes classified; 3 bytes unknown).

Residual physical interval $7481..$7484 is an unreferenced JSR $F46A between sound helpers. It may be an alternative helper entry; legal decoding and proximity alone insufficient. Redirect should inspect contracts/control references rather than declare it data.

Gameplay: active DK barrels confirmed via 10-frame Start; analysis/after-start.snapshot.json is reusable. Artificial stage selector $53=2 attempted but rendered barrels-like unsupported configuration (engine explicitly skips stage2); $53=3 reached elevators, stage4 is rivets. Corrected milestone recipes in development. $43=$73,$4F=0 requests ordinary stage initialization. Rescue attempt from stage3 used wrong stage contract; retain as unsuccessful and retry on stage4.

## Round 1 disassembly phase complete — structural classification only

ROM classification: 100.00% (49168 / 49168 bytes classified; 0 bytes unknown).

Final accepted counts: Code 25,004; Data 7,780; Image 16,384. All 35 internal regions have nonempty structural evidence; 21 code regions have explicit fixed-PRG CPU views. This completes the disassembly classification pass, not the whole workflow: independent full current-source commentary, structural scrutiny and final editorial/verification gates remain.

| Physical section | Code | Data | Image | Unknown |
| --- | ---: | ---: | ---: | ---: |
| Header [0,16) | 0 | 16 | 0 | 0 |
| PRG bank0 [16,8208) | 6242 | 1950 | 0 | 0 |
| PRG bank1 [8208,16400) | 5610 | 2582 | 0 | 0 |
| PRG bank2 [16400,24592) | 8192 | 0 | 0 | 0 |
| PRG bank3 [24592,32784) | 4960 | 3232 | 0 | 0 |
| CHR bank0 [32784,40976) | 0 | 0 | 8192 | 0 |
| CHR bank1 [40976,49168) | 0 | 0 | 8192 | 0 |

Final checkpoint: `maps/pass-001-reviewed.json`, `generated/pass-001-reviewed`, `analysis/pass-001-reviewed-verification.json`. map.validate passed; generated ca65/ld65 source rebuild is byte-identical (ok=true, byte_identical=true), ROM SHA-256 unchanged. Map SHA-256 9bfd4bf8d203100cce07aea35924ec1900523bcf221f1b42646dc1560573265a. `analysis/state.json` and `maps/current.json` match the accepted checkpoint. Earlier checkpoints retained. Latest adjustment corrected an evidence adjective: 14-byte sound lookup has an initial special value followed by increasing entries, not a wholly monotonic sequence.

The final 3 bytes were classified after evaluating the composed pulse-control/pitch-helper contract, not after obtaining a natural caller. See investigation.md and ConfigurePulseAndPitch evidence in state.json; this exact inference warrants independent review. Coarse generic-data pools and their practical reference/boundary inspection are documented in investigation.md. No raw export fallback counted as classification.

Gameplay milestone checklist in scenarios.json is complete for representative broad exploration: natural DK barrels and Jr vines/menu; artificial initialized DK elevators/rivets and Jr springboard/electrical/keys, movement/jump/climb; both rescue scenes and loop increments confirmed through inspected completion consumers. DK artificial all-rivets flags triggered stage4->1/loop0->1; Jr completed-key count6 triggered stage4->1/loop0->1. No separate credits claimed for these looping games. Failed selector2, screen-remnant shortcut and premature completion patches retained as history. Snapshot inputs are reasserted after imports. Runtime budgets: progression segments 10..240 frames / <=10000ms each; representative trace frame1 / <=5000ms. Earlier timeouts were partial progress, not successful requested-budget completion.

Execution coverage is separate: seven representative one-frame audits yielded 3,033 unique physical ROM instruction starts / 5,987 unique instruction bytes. Natural and artificial snapshots are identified in the audit. All observed starts align to the static graph; zero accepted non-code fetch conflicts. Fully paged coverage and intentional capacity0 detail drops are recorded in representative-coverage-audit.json and execution-summary.json. This is not whole-game natural execution coverage.

Toolkit: no toolkit issues found; report analysis/toolkit-issues.md. No blocker, toolkit modification, cleanup, deletion, archive or publication performed. Final disk check about29GiB free, scratch15MiB; all scratch retained. Handoff: analysis/handoff-disassembly-round1.md. Next phase is independent full-source commentary, then coordinator redirect/editorial review as required. Do not infer a new disassembly pass from this checkpoint.

## Round 1 coordinator transition — commentary active

Disassembly accepted at `pass-001-reviewed`; current phase is full current-source commentary. Consumed lead IDs: none. Input map SHA-256 `9bfd4bf8d203100cce07aea35924ec1900523bcf221f1b42646dc1560573265a`. Output/handoff pending. Prepared fresh commentary because no commentary directory existed; frozen source and map preserved. Whole-source scaffold remains pending until individually reviewed; final editorial audit reserved for coordinator.

## Round 1 coordinator transition — commentary complete

Full current-source commentary accepted for handoff by its worker: all35 regions /248 reviewed units,593 meaningful-entry/block explanations,12,144 classified instruction starts, no remaining readability ranges. Input pass-001-reviewed; output commentary/source and refreshed commentary/reading-after.asm, commentary/review.json. Fresh byte-identical verification: analysis/commentary-round1-verification.json; source SHA256 84d052682d1a1ccfdddcb72208463a6109663c5000d85a278267b0b5e82b387b. Map/state/input unchanged. Independent data boundaries and final3-byte sound contract scrutiny found no structural contradiction; details analysis/commentary-structural-review-round1.json. Consumed lead IDs none. Full handoff analysis/handoff-commentary-round1.md; uncertainties commentary/uncertainties.md. Final editorial/archive acceptance remains pending; no redirect/audit/archive/publish performed. No toolkit issues found. ~29GiB free; scratch16MiB retained.

## Round 1 redirect complete — coordinator editorial acceptance pending

Input pass-001-reviewed mapSHA256 9bfd4bf8d203100cce07aea35924ec1900523bcf221f1b42646dc1560573265a and commentary-round1 handoff. Output structural checkpoint unchanged,49168/49168 classified,0unknown,0 proposed/accepted changes. Exact empty complement and independent source investigations retained in analysis/redirect/round1-20261204-static-review/. New verified editorial lead R1-JR-COMPARATOR-DISPATCH establishes static QueueJrHudRefresh command$30/payload$F9 selection of $E70A decimal comparator via table word physical$3713. Correct bundled orphan uncertainty during final editorial acceptance; no new runtime observation claimed. Ready unresolved lead IDs none; no disassembly round needed. Other sound contracts, sequence consumers, CHR bank selector domain, mixed pools and progression reviewed with no concrete structural contradiction or promising actionable residual. Full handoff analysis/handoff-redirect-round1.md. No toolkit issues found; no source/map/input/state/toolkit changes, final audit, deletion, archive or publishing. Disk~29GiB free,scratch16MiB retained.

## Coordinator terminal acceptance — round 1

Current phase: terminal whole-ROM handoff, all required phases complete. Input checkpoint pass-001-reviewed; output current source plus commentary/audit.json and analysis/current-audit.json. Disassembly consumed no pending leads; redirect produced and resolved R1-JR-COMPARATOR-DISPATCH; final editorial acceptance applied it. No ready unresolved leads or unknown ranges.

ROM classification: 100.00% (49168 / 49168 bytes classified; 0 bytes unknown). Full current-source readability accepted, 35 regions/248 units. Fresh source byte-identity/editorial audit, store validation and portable map validation passed. Original ROM and frozen/current map identity verified unchanged. See final-handoff.md and commentary/editorial-audit.md. Historical active/pending text above describes earlier checkpoints and is superseded by this terminal record. Archive preparation only; no archive, publication, cleanup, deletion or toolkit edit.
