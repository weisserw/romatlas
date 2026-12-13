# Round 001 commentary — current-source scope complete

Completed all current classified source: 7,172 code bytes (3,534 instructions), 2,287 data/header/vector bytes, 131,072 CHR bytes. The 121 functional units explain routines, meaningful branches and data consumers; 242 shared state/hardware symbols plus four constants are used consistently. Generated per-opcode labels were replaced with descriptive routine/control names, and contiguous execution fragments were consolidated from 20,868 to 5,404 source lines. Unknown physical ranges have explicit local-byte boundary notes, not invented semantics. No current-source ranges remain pending.

Readability assessment: all classified code is readable at the supported mechanical level. Comments explain stack/inline-pointer contracts, task scheduling, bank writes, audio streams/envelopes, tile probes, map tile/attribute expansion, actor array layout and OAM composition. Game meanings remain tentative where the evidence is narrow. Examples: BuildActorSprites and ActorEmitMetasprite describe20-slot alternation/CHR reservation/clipping; NmiAudioTrampoline explains the synthetic return frame; ShiftAddAY and Divide8 explicitly avoid incorrect general arithmetic/guard claims. TitleCopyPalette documents the X = $20 wraparound256-byte copy. Generic data and CHR have role/boundary notes with honest consumer/asset uncertainty.

All 3,586 full-ROM scaffold entries and 121 discovered units have source references and reviewed mechanical explanations. This is current-source review credit; final editorial_audit remains pending and no audit command was run. Whole-ROM classification remains53.61%,121,629bytes unknown. Classification maps, internal state and frozen commentary maps remain SHA27bd7cdef7ca16698d11b40d200ce609451a23bd24aa694108fce8303de42b7e.

Fresh final verification: ok=true, byte_identical=true; source/game.asm SHA6f7fe56951de508cc907caff249edce4b9ae3a6b5adb724edf43fbfe2bf2e0e3; symbols.inc SHA7023a436f7de56d2ad1d4310621fff7aeaf558c29fddfbe6d4c78069b8ff7815. reading-after.asm refreshed after that verification. Input ROM SHA583d207b3c0c51dbabb5f5243c80d873f9de599a7a1632d9f1fd8c17042e1968 unchanged. Full phase checkpoint: ../analysis/round-001-commentary-summary.json and verification report. Frozen before/, reading-before and source assets preserved.

See uncertainties.md and redirect-questions.md. No new runtime reachability claims or toolkit changes. Existing NES-001 remains one confirmed documentation/API usability bug, zero suspected bugs/missing features, no blocker; no new toolkit findings. See ../analysis/toolkit-issues.md. Next phase is redirect.

## Preserved work log

# Round 001 commentary — in progress

Prepared supported NES commentary baseline; initial preparation rebuild byte-identical. Frozen before/, baseline.json and phase1-state.json preserved. All 7,172 classified code bytes mechanically read; 121 candidate editorial unit explanations saved in analysis/round-001/commentary-units.json by edit-commentary.py. This does not yet confer finished-source review credit.

Remaining same-phase work: apply explanations to source/game.asm; introduce shared hardware/RAM/actor/audio symbols and bank-aware call/branch names; inspect consistency and correct mechanical uncertainty; annotate all 2,287 classified data/header bytes and 131,072 CHR bytes plus unknown boundary notes; complete review scaffold; fresh verification and reading-after copy. No range is yet claimed source-complete. Structural maps/internal state unchanged. No final audit run.

Applied first coherent full-source batch: all 3,534 decoded instructions now use 121 functional explanations, 490 bank-resolved control labels and 240 shared hardware/RAM symbols. Header, vectors, uniform data, CHR and all unknown incbin boundaries have explicit source notes. Fresh verify passed byte_identical=true after the batch. Mechanical consistency review remains in progress; review credit is provisional until the source scan and final handoff refresh finish. Identified multiplication helper nuance (ROR scratch-high) for explicit documentation rather than overclaiming general arithmetic semantics.

Coordinator consistency check: named FrameChrSlot2/3 at012A/012B alongside the existing first two CHR slots. Fresh verify remained byte-identical; reading copy and phase/hash reports refreshed. No remaining current-source work.
