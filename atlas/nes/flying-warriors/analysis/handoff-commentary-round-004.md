# Round004 commentary — current-source readability complete

Current-source readability is complete across all classified source, with no pending classified rows or concrete affected-old frontier. Final editorial/archive acceptance remains pending; no final audit was run. Assessment: analysis/commentary-round-004/readability-assessment.md. Exact empty remaining-ranges.json and complete phase/scope-check records are in the same directory.

Preparation repair: the ENTIRE prior commentary was moved intact to analysis/round-004/commentary-round-003 before documented prepare. The original round001 frozen files and round003 maintained source remain historical and unchanged; preparation.json verifies every historical file hash. The fresh canonical baseline/state/reading-before and manifest now describe current round004. This repaired workspace preparation, not a toolkit defect.

Classification remains 260481/262160 bytes (99.36%): 68763 Code, 93414 Data, 98304 Image, 1679 Unknown. New reviewed scope was 402 Code bytes/220 instruction records and 2537 Data bytes/190 intervals. Reused 1649 prior classified source blocks and all 2340 prior unit identities; all prior source aliases and operand definitions are retained. Current scaffold: 2092 rows, 3063 unit-inventory records, all reviewed with valid source-relative locations. Shared meaningful units link split instruction rows, including 313 inherited rows whose enclosing reviewed units were previously unlinked. The canonical scaffold IDs/offsets/lengths/kinds match the fresh baseline exactly.

Source covers NMI synthetic $F50E return/$F50F caller RTI-frame reconstruction, finite BRK/RTS and JMP veneers with explicit null-target limits, two-byte renderer decrement, coordinate clamp, actor flag dispatch, arena edge mask, field-seven sound suppression, saved sequence restoration, timed queue setup and effect composition. New resource bytes are exposed with local names and mechanical format/consumer notes. Ninety effective-bank-resolved CPU-view constants replace 176 numeric data-read operands; consumer-symbols.json retains physical/CPU provenance. Scratch aliases remain context-specific.

Important corrections: $22 is TransferFlags, not the PPU mask shadow; its mask wait narrows the current mask through AND. $0752/$0753 restore a fallback sequence pointer to $0700/$0701, not object/facing fields. Renderer $835C words are RAM staging destinations, not script pointers. Four-field display profiles feed CHR/audio/script/palette services. Old stale table/fill/AI/transfer unknown statements were corrected without discarding unit identities. NmiEntry now states the exact stack dependency. Menu marker scanning replaces its cursor with relative scan Y+1 rather than adding the previous cursor.

All null wrappers are structural only: no natural invocation, valid callee, successful return or address-zero Code claim. Software interrupt inline pairs remain Data (service index then PRG selector). Exactly five $FF bytes at physical $0B7DF..$0B7E3 are Data; preceding $0B7DE is $0D and stays Unknown. All 1215 executable CHR candidate bytes stay Unknown despite three immutable origins because NES-001 lacks uploaded execution views. Remaining 464 PRG bytes retain localized entry/boundary limitations. Unresolved game/resource names, mixed-pool schemas and dynamic selector domains are explicitly qualified in source and uncertainties.md.

Fresh verify ok=true, byte_identical=true; reading-after refreshed. Read-only archive.editorial_status checks all 2092 regions and 3063 unit records as reviewed; its sole remaining reason is final editorial audit pending. No archive execution or final audit. Historical construction scripts reconcile.py/finish-source.py/finalize.py must not be rerun over maintained source; check-scope.py is the read-only repeatable contract/fidelity/preservation check.

Exact SHA256 identities:

- `input/game.nes`: `0e65e078ad6d27adc602243b34e92777bdb0204f07ca5049d92bfc5c16d4e4a6`
- `maps/current.json`: `9aa2f27dff084ce877ac2f2271721950e2bf4e745c3844514504e33f7c3c23f5`
- `analysis/state.json`: `9aa2f27dff084ce877ac2f2271721950e2bf4e745c3844514504e33f7c3c23f5`
- `commentary/baseline.json`: `9aa2f27dff084ce877ac2f2271721950e2bf4e745c3844514504e33f7c3c23f5`
- `commentary/phase1-state.json`: `9aa2f27dff084ce877ac2f2271721950e2bf4e745c3844514504e33f7c3c23f5`
- `commentary/manifest.json`: `4fcee1ba8719adb556fc3be03f21b6eb44587082a71de94d739029bee9b5b638`
- `commentary/reading-before.asm`: `b9efb9f7c2da2328d9b2d7613364e583e57d8617ecef4f9a22c6b35aba8c9d2b`
- `commentary/source/game.asm`: `245887a4312b870c3942b6246287912ae17e14edbc08324ec491b90471046c96`
- `commentary/source/symbols.inc`: `6c40f2154c88a93b4204128bd6b2b45632603828de8d5753108aa0f602acbfff`
- `commentary/source/mapping.json`: `9aa2f27dff084ce877ac2f2271721950e2bf4e745c3844514504e33f7c3c23f5`
- `commentary/reading-after.asm`: `df981f89ec627e780fa077b991fd9901bd9ceb0af3462f731f609bedaf526829`
- `commentary/review.json`: `dbdc16bac6c37e3bbfa17008c57327591d261d66a232a7a968944b9c58174871`

Source has 58727 lines. scope-check.json includes verification and all identity/preservation evidence. Archive document-selection inventory is refreshed: all 55 Markdown files are accounted for, with 46 additional documents selected and no omitted documents; archive remains unexecuted. No disassembly/redirect experiments, structural/map/state/toolkit edits, cleanup/deletion, publication or external sharing occurred. Source/assets/state remain local. This phase does not claim whole-ROM classification, terminal exhaustion or full hardware/game compatibility.
