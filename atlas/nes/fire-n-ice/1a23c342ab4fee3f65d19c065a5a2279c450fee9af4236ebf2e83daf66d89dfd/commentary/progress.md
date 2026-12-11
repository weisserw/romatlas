# Pass-003 current-source commentary complete

Preserved the entire prior25-file commentary tree at analysis/round-3/history/commentary-pass-002-20261210 with a sibling per-file SHA256 manifest before changed-baseline preparation. The original tree is also retained intact in commentary-pass-002-original-20261210. Both copies rechecked against the manifest.

Reused454 valid prior meaningful units by physical identity and refreshed affected dependencies. Read all2478 new instruction starts/4926 code bytes; authored132 new code units and31 data units/777 bytes, for617 meaningful units total. Revised17 initial and40 further concrete stale dependency descriptions, including E437 immediate-return versus E438 conditional ring writer; six new movement labels now say Stage rather than Queue. Added435 control symbols,900 storage operands,72 CPU aliases for data,7 hardware writes and19 task-field aliases. Coalesced only physical/CPU-contiguous instructions.

All15958 scaffold entries reviewed with current source locations; all15829 code fragments covered (13351 retained,2478 added). All125 Data regions, one Image region and three Unknown bytes have source explanations. No pending readability range. Coverage and617-unit catalog: analysis/round3/commentary/readability-coverage.json and unit-catalog.json. Conditional mapper/scheduler/stack/RAM/math contracts remain explicit; unknown game meanings are documented without inventing roles.

Fresh verification ok=true/byte_identical=true at source57202d7a10715bd6d23c1a202963bcbaf16c798342f1996514a7d87cf7710ae6. Reading-after refreshed afterward; report analysis/round3/commentary/final-verification.json. ROM/map/state and frozen baseline identities verified. Classification remains incomplete262157/262160, three Unknown bytes6037/11105/124076; rounded100.00% is not completion. Runtime coverage unchanged. Existing NES-001 has a verified workaround/no blocker; no new toolkit issues found. Final editorial_audit remains pending; no audit/archive/publication/redirect performed.

## Final editorial acceptance

Reused the sound full current-source review and targeted changed dependencies. Fixed four stale claims of classification gaps in world completion formatting, cinema split IRQ, cinema object setup and actor movement; retained actual game-facing uncertainty. Matching review/catalog summaries updated without changing source line counts or assembly instructions. Confirmed E437 immediate-return/E438 conditional writer and three honest Unknown notes. No pending readability ranges.

Initial supported audit exposed 15304 Code rows whose reviewed catalog unit was mentioned only in summary, with an empty units array. Preserved failure in analysis/final-editorial/initial-audit-failure.json; attached existing physically enclosing reviewed units and validated entire-fragment containment. Unique meaningful units remain617; per-fragment audit occurrence count is separate. SourceSHA2561bc80fe267cb7655bf76aeb0862ca430494fb9c43cb457cff3a007b403f620b1. Findings in editorial-audit.md; final verification/audit and refreshed reading records in audit.json/verification.json. No classification, ROM, toolkit, archive or publication change; NES-001 workaround/no blocker, no new toolkit issues found.


## Pass004 Manual fallback commentary complete

Preserved the entire prior commentary tree at analysis/round-4/history/commentary-pass-003-pre-fallback and verified its sibling SHA256 manifest before fresh supported preparation. New baseline/state match pass-004-manual-fallback, map SHA256699a8df2090181bb0db2740156a1faed550b4d4fbb06e977e3224758b299b9a5. Fresh generated before/ remains frozen; maintained source carries all prior labels, instructions, operands and sound prose.

Reconciled all15958 scaffold entries, all617 unique meaningful units and per-Code contained-unit credit. Exactly three former Unknown rows became Manual Data; their source notes retain bounded prior inspection, exact opcode/literal alternatives and unknown meaning, now explicitly identifying the user-directed fallback as lacking structural proof. No other structural changes. Full current inventory/source locations checked; no pending readability range.

Corrected seven further obsolete gap claims after inspecting classified continuations: DrawObjectComposite, InitializePasswordPageText, PrepareWorldCompletionDisplay, GateCinemaObjectSequence, StopRoundTasksAndFade, RunAlternateModeLoop and WaitForActorIdleTimeout. The alternate-mode loop exits when game-state bit0 is set; corrected that concrete reversed predicate too. Updated affected catalog/review summaries and adjacent fallback references; line counts unchanged. Sound prior full-source review reused.

Fresh supported verify passed ok=true/byte_identical=true; reading-after refreshed. Source game.asm SHA2560136cad55066d1fff66035a9c1dae7176bd692733390cff7f1b43b056c6ac242. Coverage/catalog: analysis/round4/commentary. All262160 bytes internally classified, zero Unknown;262157 evidence-backed plus3 user-directed Manual generic Data bytes. Structural ambiguity and runtime coverage unchanged. Final editorial_audit pending for separate acceptance. No final audit, runtime replay, toolkit edit, archive, deletion, publication or new research performed. Existing NES-001 workaround remains valid; no new toolkit issue.


## Pass004 independent final review complete

ROM classification:100.00% (262160/262160 bytes classified;0Unknown). Exactly262157 bytes evidence-backed plus3 explicitly user-authorized Manual generic Data bytes6037/11105/124076; their code-versus-literal roles and meanings remain unresolved. This is not whole-ROM evidence-backed structural proof or new reachability/execution coverage.

Full inventory inspected independently:15958 reviewed scaffold entries exactly partition262160 physical bytes;617 unique meaningful reviewed units and15921 repeated unit occurrences; every Code fragment physically contained by an existing reviewed unit; all source locations valid; no pending readability ranges. Sound prior617-unit review credit retained. Map/prose fallback records agree on one-byte Data/Manual/confidence0 and preserve explicit uncertainty.

Targeted actual prose/instruction review checked seven prior continuation/exit corrections. Two additional defects repaired: stale editor confirmation wait-gap wording now describes the task-stack continuation past the classified separate palette tail; transform summary now distinguishes immediate FCF4 RTS from the separate FCF5 working continuation. Repeated review/catalog summaries synchronized; line counts, instructions, labels, operands and physical boundaries unchanged. Findings in commentary/editorial-audit.md. All prior audit/verification/review/source findings preserved in final-review/prior-*.

Supported python3 /root/romatlas/scripts/commentary.py audit . --json exited0:ok=true,byte_identical=true,editorial_audit=true,reviewed_regions=15958,reviewed_units=15921. It performed fresh verification and refreshed reading-after.asm; independent reading expansion comparison passes. Evidence final-review/{audit-output,audit,verification,independent-coverage}.json.

SourceSHA2565132c879005551721a77a72751a3424e26cff088168903717f00d750ff8866b5; map/state baselineSHA256699a8df2090181bb0db2740156a1faed550b4d4fbb06e977e3224758b299b9a5; ROMSHA2561a23c342ab4fee3f65d19c065a5a2279c450fee9af4236ebf2e83daf66d89dfd; readingSHA256b5747ad8c121638c76a7b15be376fa040b59d519ee28b0bec066755fd16a2c3f; auditSHA256cb19485d720f22584496b27871e44198f4582a84e9e5a9a772c43b1e05b8af59; reviewSHA25669794bd4d56bfcbeb2e8b870b203695bb4cb2ce37428bb4f24e9158b3ec50454.

Conditional mapper/task-stack/RAM helper contracts and unresolved game meanings remain explicitly documented. No further structural research, ROM/map edits, toolkit changes, runtime replay, archive, deletion or publication. ExistingNES-001 workaround remains; no new toolkit issues found. Free disk26GiB/scratch136KiB. Final review complete; no live audit process remains.
