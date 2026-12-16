# Round 2 commentary progress

Phase: round2commentary, in progress. This is an interrupted working checkpoint, not a successful phase handoff. Entire pass001 commentary is preserved at `analysis/round-02/commentary-pass001-preserved`; fresh pass002 baseline was prepared byte-identical.

420 exact unchanged classified physical regions retained reviewed explanations and source, without copying stale whole assembly. CPU RAM/hardware and established routine aliases were carried consistently into new instructions. Seven newly classified title/replay/cave and PPU-frame Code regions have functional/control explanations; nineteen new Data regions explain uploaded trampoline, palette/music/pattern selectors, animation arrays and split PPU/map rows. Six Unknown fragments have honest ownership notes and remain Unknown. Source locations were refreshed for the scaffold and named units.

Fresh byte-identical verification passed with source hash `3b336f45f5cb681ceb0f77328b7b0344d0d4b20eec8e4a1bda2a8f7373270ea8`; reading-after.asm refreshed. Final editorial audit remains pending.

Exact remaining scope is persisted in `analysis/round-02/commentary-frontier.json`: 298 Code regions and 251 Data regions, plus affected old dependency prose/aliases that still claim newly classified successors or targets are unknown. Continue this same commentary phase. Working scripts/decisions are under `analysis/commentary-round-02/`; do not rerun carry.py or already-applied batch scripts over the maintained source. checkpoint.py is safe for location/frontier refresh. Primary structural evidence remains `analysis/disassembly/round-02/review.md`; no classification was changed.

## Continued source batches

Reviewed the newly classified bank-zero title/message transitions, frame-selector continuations, effect contacts and map-cell mutation, action/primary/secondary/actor responses, inventory action dispatch and movement/damage continuations through physical 8062. Added functional routine and shared-tail symbols; corrected carried title-parser aliases outside bank one and affected old unknown-boundary prose. Source batches rebuilt byte-identical; remaining exact pending regions remain authoritative in analysis/round-02/commentary-frontier.json. Work continues in commentary; no successful phase handoff.

## Current continuation frontier

All 292 Data regions now carry reviewed source explanations; six Unknown fragments remain unchanged and explained. Source now includes193 additional descriptive internal control labels and explicit CPU-space aliases distinct from physical stored-data labels. Reviewed code covers further inventory/animation movement commands and jump/slope/terrain continuations through physical13158. Shared RAM $016F/$0170 has scoped HUD-comparison versus scripted-motion target aliases after inspecting both consumers. Current pending classified inventory:196 Code regions; exact ranges in analysis/round-02/commentary-frontier.json. Affected old dependency prose and symbol/control-label finishing remain pending across that code scope. Last coherent code batch verified byte-identical; subsequent correction changed prose only. Continue same phase, no redirect handoff.

## Bank-zero and title/editor coverage

All bank-zero classified Code now has reviewed source explanations, including the large mirrored terrain/pose obstacle block, classifier/pickup/map-patch handlers, camera row/column construction and PPU uploads, fades, five-digit decimal carry chain, cave interludes and ending command flow. Affected bank-zero stale unknown-boundary comments were corrected; existing useful mechanics were retained. Corrected the former counter place aliases: RAM $0140..$0144 is one five-digit chain. Completion callback $FD1F composes two upward player-position helpers; the earlier structural prose calling it a camera callback is terminology only and does not change classification.

Bank-one interface, timed-pattern, title presentation, name-editor and high-score insertion routines now have functional explanations and scoped symbols for reused parser/editor/map RAM. Current pending inventory:137 Code regions in banks one through three. All Data and Unknown scaffold entries remain reviewed. Exact frontier is analysis/round-02/commentary-frontier.json. Continue this same phase; final readability and audit gates are not declared complete.

## Ordinary and secondary actor state coverage

Both bank-zero and bank-one classified Code are reviewed. Additional bank-two work explains actor terrain pursuit, direction/cadence selection, ballistic integration, fixed-slot initialization, five secondary-kind state machines and shared contact/movement/profile/descriptor helpers through physical70872. Introduced scoped velocity aliases for fields reused from tile caches/counters, corrected secondary descriptor-ID versus ballistic-fraction naming, and documented the six-byte position descriptor layout. Remaining exact scope:86 Code regions (52 bank two,34 bank three), plus affected old dependency prose/control/field consistency finishing. Fresh byte-identical verification passed. Same commentary phase continues.

## Banks zero through two readability checkpoint

All classified Code in banks zero, one and two is now reviewed;34 Code regions remain in bank three. New bank-two source covers primary-kind phase machines, target tracking and inclusive bounds, HUD/metatile PPU work, tile actions, inventory projectiles/two-slot effects, camera-region queue records and replay initializers. Preserved exact capacity/flag distinctions, including action slot two relying on caller capacity and replay initializer B retaining its frame countdown.

Concrete consumer-based corrections: quadrant lookup bytes are terrain/action type codes; metatile graphic records are4x4 nametable glyph layouts, distinct from2bpp CHR pixels. Camera effect record families have stride four with three consumed values; the fourth byte remains unresolved. Renamed the tile-mutation saved pointer to PPU address fields, and added missing action/two-slot high-coordinate symbols and descriptor field constants. Meaningful physical handler-table labels remain separate from CPU aliases. These are commentary/meaning corrections only; classification/checkpoints remain unchanged. Fresh byte-identical verification passed; exact unfinished ranges remain in analysis/round-02/commentary-frontier.json. Continue bank-three code, then finish affected stale prose and coherent source checks before handoff.

## Full inventory reviewed; coherence finishing remains

All1001 scaffold entries now reviewed:703 Code,292 Data and six Unknown fragments. Classified-source region backlog is empty. The34 final bank-three Code regions have meaningful source explanations for sprite preparation/clipping, ending stage/text/OAM mechanics, event masks, inventory/HUD construction and special-cave initialization. Source batches verify byte-identical. Newly inspected special-cave low-nibble selection identifies the final64-byte block as16 structured sprite records; its source name/format explanation now replaces the earlier generic fallback without changing Data classification.

Remaining before handoff: carried bank-two/three stale unknown-continuation prose, ending/special-cave/interface symbol coherence, source/unit metadata checks, fresh final verify/read and compact handoff. Exact coherence checklist is in analysis/round-02/commentary-frontier.json. This is still commentary in progress; no completed handoff or editorial audit yet.

## Round 2 current-source readability completed

All classified source at pass002 is readable: 703 Code regions (41,742 bytes), 292 Data regions (89,334 bytes including header), and six explained Unknown fragments (12 bytes). All 1001 scaffold entries and 1,650 compact routine/structure units are reviewed. Preserved 420 unchanged classified regions and valid prior review, then completed all 305 new Code and 270 new Data regions plus affected old dependencies. No readability gaps remain.

Source uses meaningful routine/control/table/CPU-RAM/field symbols, scoped aliases for reused actor/editor/ending storage, and light mechanical explanations with explicit unknown meanings. Code/data ownership and effective bank context are preserved. Newly resolved source meanings include the 16-record special-cave sprite family, 4x4 metatile glyph layouts versus quadrant terrain types and CHR pixels, four-byte camera effect stride with three consumed fields, five-digit counter places and caller-owned loop/capacity contracts. Remaining meanings and original edge mechanics are documented in commentary/uncertainties.md.

Fresh final verification passed byte-identical; reading-after.asm refreshed. Source/review coherence checks report no errors and full reviewed Code coverage. Frozen baseline/current map/internal state/checkpoint all remain SHA256 6fda4fa410d81497a9145f6ebf4357067070e25aa60640316393fa41e736354a; input ROM identity is unchanged. Terminal editorial_audit stays pending and was not invoked. No toolkit/classification/archive/delete/publish change.

Completed handoff: analysis/round-02-commentary-handoff.md. Exact counts/hashes/provenance: analysis/commentary-round-02/final-report.json. Commentary frontier is complete with no pending source ranges; the six unchanged structural Unknown fragments remain for coordinator-owned redirect.

## Round 3 current-source readability

Entire pass002 commentary preserved at analysis/round-03/commentary-pass002-preserved before fresh preparation. All 1000 unchanged physical scaffold ranges retain valid review credit; the former three-byte Unknown range is now the reviewed terrain result-two helper. Updated adjacent zero-result prose, residual uncertainty notes and all shifted source locations. All 704 Code regions (41,745 bytes), 292 Data regions (89,334 bytes) and five Unknown fragments (9 bytes) are explained; 1,651 compact units reviewed. No readability backlog remains. Fresh byte-identical verification passed and reading-after.asm refreshed. Source/review consistency checks report no errors. Terminal editorial audit remains pending and was not invoked.


## Pass004 manual fallback commentary and final editorial review

All current-source readability is complete:1001 reviewed entries (704 Code,297 Data) and1651 reviewed units; no gaps. Reused all valid prior review and preserved entire prior commentary plus final artifacts under analysis/round-04 before fresh baseline preparation. Updated only ten source-comment lines at the five user-directed Manual generic Data boundaries; retained exact assembly, assets, prior ambiguity and historical rejection evidence. Meaning remains unknown; the designation does not prove structural Data ownership.

Code41745/Data89343/Unknown0, including nine Manual fallback bytes; evidence-backed total131079/131088 stays separate. Current map, state, pass004 checkpoint and frozen commentary baseline/state all hash48d8e393838d4c88edfcfd750c444e9592de74dbea865129256be51f6ee65e34. Full inventory partition and all source references checked. Human editorial review completed; supported strict commentary audit passed fresh byte-identical rebuild with1001 entries/1651 units/editorial_audit=true. Reading copy refreshed. game.asm SHA256d1398f31d321cf34d1bd0daf539c6301c31505f90ddb105c2bafa67171db91d0; symbols.inc unchanged75aaba6d6a1bb3d51f510c05898587a7a04a1f60dff3f5c0e0db3a5b8d6d74b6. Input hash unchanged.

Evidence:analysis/commentary-round-04/inventory-coherence.json, final-report.json and commentary/audit.json; human findings commentary/editorial-audit.md. No classification/toolkit/archive/delete/publish change. Existing NES-UPLOAD-001 remains documented; no new toolkit issues found. Coordinator owns archive-options and final acceptance.
