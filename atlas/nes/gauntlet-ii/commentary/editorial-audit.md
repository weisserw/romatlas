# Final editorial acceptance — 2026-12-13

Accepted current-source readability and editorial inventory for round02-disassembly-b, with whole-ROM classification still incomplete. Reused valid prior review credit for 599 physical scaffold entries and 322 meaningful-unit records; no mandatory whole-source reread or semantic reinvestigation was performed.

Targeted checks covered review status/source locations, known-address operand consistency, residual boundary notes, request/record/display distinctions, CHR graphics/container boundaries and original notices. Sixteen direct player-request operands at $73..$76 now use PlayerStageRequests+1..4 with explicit zero-page widths. Source comments already explained these roles; no prose rewrite was needed. Indexed reads at $8000/$8001 remain raw speech-window addresses: they are not mapper-register reads.

The first final toolkit audit rejected region-29 because it lacked an attached reviewed unit. Inspection found 217 such Code scaffold fragments, despite reviewed explanations/source locations. Added compact physical fragment records with established summaries and fixed-bank context, preserving all 322 prior records and scaffold identities. The resulting 539 records include scaffold fragments of routines, not 539 independent routines. Removed stale classification-gap sentences from 18 review summaries; the described calls, inline messages and queue handling are now classified. These were inventory/editorial defects, not toolkit issues.

Final `commentary.py audit` passed: ok=true, byte_identical=true, reviewed_regions=599, reviewed_units=539, editorial_audit=true. It performed fresh verification and refreshed reading-after.asm. Configured `/root/romatlas/target/release/romatlas` also returned ok=true for `map validate maps/current.json --rom input/game.nes` and `store validate input/game.nes --store analysis/state.json`.

Identities:
- ROM SHA256: 4143483afe79c9f2b8acd8f85e3a5e9e62ff244af5e59e7aefe5ab8faf5f5c2b
- Current map and internal state SHA256: 748bd32ff8eaf2b9c069e2c96378be447f8674d83775de0422d3094d4b34bf99
- Final source/game.asm SHA256: 4f2182b9a8fcb572122a32cecafc6200f3458f9c660fba625005a7ef845e987d

Classification remains 262156/262160 bytes (99.9984742142%). Physical 122429..122431 (PRG14, CPU $DE2D..$DE2F) and 128836 (PRG15, CPU $F734) remain structurally ambiguous and undecoded. Review of the accepted redirect reasoning is the coordinator's separate gate; this editorial acceptance neither reopens it nor proves classification, natural reachability, ending coverage or hardware/game compatibility. Semantic uncertainties remain in uncertainties.md. No source readability range remains pending.

No classifications, map/state, ROM, toolkit or historical artifacts changed. No investigation, archive, publication, cleanup or deletion performed. No toolkit issues found; see ../analysis/toolkit-issues.md. All source/assets remain local. Disk 24 GiB free; scratch 160 KiB.

## Manual fallback final editorial acceptance — 2026-12-13

Accepted current-source readability and final editorial inventory for manual-fallback-disassembly. Classification is 100.00% (262160/262160), zero unclassified: 262156 evidence-backed bytes plus four expressly authorized Data/Manual bytes. Physical 122429..122431 and 128836 retain unresolved Code-versus-Data ambiguity and unknown meaning; this exception is not structural proof. Exact local bytes A6 16 60 and 60 remain preserved through incbin.

Substantive targeted inspection covered both changed boundary comments and adjacent control flow, consistent RAM/request naming, CHR graphics versus stage-container descriptions, uncertainty prose and prior editorial fixes. Independent complete-inventory reconciliation matched all 599 current scaffold entries against current map/state, checked all reviewed statuses and source locations and retained all 539 units. The 597 unchanged region records equal their preserved prior reviews; all curated source lines except four boundary-comment lines are unchanged, so valid review credit applies across all classified source. No readability backlog or deferred editorial ranges. Historical count/unknown statements in earlier dated sections are retained as history; current manifest, review summaries, source and uncertainty notes reflect the fallback accurately.

Fresh supported verify and read passed, followed by commentary.py audit with ok=true, byte_identical=true, reviewed_regions=599, reviewed_units=539, editorial_audit=true; the audit performed another fresh rebuild and reading refresh. Configured /root/romatlas/target/release/romatlas map validate maps/current.json --rom input/game.nes and store validate input/game.nes --store analysis/state.json each returned ok=true. See analysis/fallback-editorial/inventory-check.json, map-validation.json, store-validation.json and audit-output.json.

ROM SHA256 remains 4143483afe79c9f2b8acd8f85e3a5e9e62ff244af5e59e7aefe5ab8faf5f5c2b. Map/state SHA256 remains 499962c28180f674ae756d027609c0dc928d27eb8a0733446c81ae683ece30be. Source/game.asm SHA256 remains c30b11dfadeab8fc7fdc0d2259dfd1503fda0752eaeefaa8c6c21272db768248. Editorial acceptance measures inventory and reviewed readability, not semantic omniscience; uncertainties.md remains applicable. No new structural, natural reachability, gameplay completion or full compatibility claim follows. No source byte, ROM, map, state, toolkit, historical record or frozen before artifact changed. No research, archive, deletion or publication. Disk 24 GiB free; scratch 160 KiB.
