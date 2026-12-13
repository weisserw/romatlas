# Commentary round 001 — current-source readability complete

Current status: all current classified source reviewed; no readability frontier remains. Earlier checkpoints below are historical. Final verification/read refresh and scope assessment are complete; final editorial/archive audit remains pending. See scope-assessment.md and ../analysis/commentary-001-handoff.md.

Frozen baseline is maps/pass-001.json, SHA256 81ec45fabe36b0c07a663b6262ff6f2fe5d9d7aa7c5ba8d6feb316cff902de84. Preparation preserved commentary/before and phase1-state.json; source is independently edited. Structural state/maps remain unchanged.

Reviewed CPU $8000-$8FAA (physical $000010-$000FBA), including startup, frame scheduler, NMI, controller reads, CNROM bank selection, PPU transfers, palette/HUD/sprite drawing, initialization and audio-cue wrapper. Added meaningful routine explanations, selected branch notes and consistent address aliases. Data/unknown boundary notes and review-record source line refinement remain to be completed before this covered prefix earns final phase credit. Work database and repeatable source transformation: analysis/commentary-001/semantics.json and apply.py; source generated only from frozen before by the owned commentary transform, never by the ROM source generator.

Exact next semantic-review frontier CPU $8FAB / physical $000FBB. All remaining source through physical $010010 requires review, with graphics backing data explained as mixed graphics/uploaded records rather than all pixels. Review scaffold remains intact. Pending final review includes checking all comments against callers/consumer evidence, per-unit source lines and full boundary notes.

Latest coherent edit verification: commentary.py verify returned byte_identical=true, ROM hash unchanged. Source hash bc62f8adaae377b0655de51ddeac916f6dfc2b056e92b328c8f238a85daa0943. No final audit run. No handoff to redirect. Scope is the entire current classified source; this is an active resumable prefix, not successful commentary completion.

## Checkpoint 001-B

Reviewed scrolling/scene renderer through CPU $9B17, physical $001B27. Exact next semantic frontier is CPU $A7F3 / physical $002803 (intervening table/unknown data still needs full boundary-note review). The entire $8FAB-$9B17 scrolling family now has routine and selected branch descriptions: bidirectional world/parallax motion, staged tile/attribute/collision output, segment links and five-byte uploaded location records. Added mechanical RAM symbols for these fields and retained transition-timing uncertainty. Fresh verify returned byte_identical=true, source hash d327997e1c95abcdd068d2daffe2dbb3d884b9a84198adf1f8b71f51a7dae9bc. Prefix data-boundary notes, source line references, branch-symbol refinement and all later code remain pending.

## Checkpoint 001-C

Code semantic review now covers CPU $8000-$9B17 and $A7F3-$BB30 (classified code only; physical offsets include the header). Next unreviewed code is CPU $BB83 / physical $003B93. All non-code/Unknown inclusions now carry local boundary/role notes; their scaffold source references and review-credit reconciliation remain pending. Added actor structure-of-arrays fields, animation/metasprite mechanics, player input/motion/state transitions, event timers/scripts and the source-supported scene-exit sequence. Branch notes now also provide descriptive address aliases; fixed-width operands remain intact.

Fresh verification after this coherent batch: byte_identical=true, source hash 5e19dddf55c73d9de91b3d777e72362c141d54af01f991f8ed641dacdd4a7a62. Refreshed commentary/reading-after.asm. Whole current-source readability remains incomplete. Later code $BB83-$FFF9 (where classified), full reviewed-prefix consistency check and precise unit boundaries remain pending. Final editorial audit stays pending.

## Checkpoint 001-D

Semantic routine coverage now reaches CPU $E0D1; next unedited code frontier CPU $E0D2 / physical $0060E2. Later source through the audio engine has been retrieved for inspection, but does not yet receive review credit. Added item/NPC movement scripts, kind dispatch, inline-return contract, actor spawn scripts, collision/damage, map transition and counselor-selection explanations. Exposed exact carry/clamping differences without silently correcting encoded behavior. Latest verify byte-identical, source hash c14cbebf8ff86ff86fdaddf3e8bddac3e7028acc83adda73b7016620baf703fe. Remaining: map/screen/resource/room/item/audio explanations from $E0D2 onward; full scaffold credit/source-line reconciliation; precise routine units; focused consistency checks and final verification/read refresh.

## Checkpoint 001-E — semantic pass complete, reconciliation active

All 9,456 currently classified instructions have now been inspected in compact source order, with routine/branch behavior descriptions across startup through sound commands. All 15 accepted non-code blocks and 74 unknown ranges have local role/boundary notes; unknown classification remains unchanged. Source currently has 465 routine/entry descriptions, 154 selected branch notes, RAM/hardware/control constants and 480 routine/data review units. These counts support inventory reconciliation, not prose-quality proof.

No semantic source range remains unvisited. Remaining handoff work is the focused source/record consistency assessment, unit/scaffold coverage validation, map/state/frozen identity checks, uncertainty/correction records and final fresh verify/read refresh. Latest verified source hash 200452c54d0331b18ace010d9d2cee0b1a08017bae6f8df9062e4588087620f3; byte-identical=true and reading-after refreshed. Final editorial audit remains pending by workflow design.

## Final checkpoint 001-F

All current-source readability work complete after full physical-order inspection and focused consistency refinement; no pending source ranges. See scope-assessment.md for substantive scope/evidence and uncertainties.md for localized limits. All 20,017 Code bytes are covered by precise code units; all 9,545 scaffold records and 480 units reviewed, source references checked. Frozen map/state/ROM identities unchanged. Fresh final verify: byte_identical=true; source SHA256 791e2f72240435d12bca59c3bbc502acf6d10251c477d6cf477a7c65bdaaa930. Reading-after refreshed; SHA256 6f4e6ade4556c75fc5b49d41a91ff4f7c740f477b0e2a9e2072e3b54c3407731. Machine assessment scope-check.json refreshed against these final hashes. Final editorial audit deliberately pending. No toolkit edits; two existing documentation/API-schema issues remain nonblocking.
