# Commentary round 001 — current-source gate complete

Input: pass-001-final, map/state SHA256 6d60ea202081e1b95bd3af880687e3f77644af59b55309fadf86b47272b62eeb. Prepared once through the supported commentary script; before/, baseline and phase1-state remain frozen.

Reviewed all 779 inventory entries: 598 Code, 35 Data, 14 Image and 132 Unknown. All 19,915 currently classified code bytes have routine/control-flow prose and names; data/assets have format/boundary notes. Inventory contains 636 reviewed meaningful routine/structure records with physical ranges and execution views. No current-source ranges are deferred.

Coherent milestones: fixed-bank engine/audio/HUD/NMI and shared symbols; complete non-code/unknown inventory; car-stage PRG0/1; river/Statue PRG2/3; foot/museum PRG4/5; presentation/menu/credits PRG6/7; remaining trampolines; RAM/constant/branch integration. Each coherent source batch rebuilt byte-identically. Cross-check against saved scenarios corrected the initial scene-prefix mix-up before handoff; mechanical descriptions were retained. Shared RAM contracts and scene-local aliases remain explicitly distinguished.

Integration refined 236 branch names to purpose-specific joins/loops beyond the first conditional fallbacks. Examples: Car_TestProgressOne, Car_SelectLaterProgressBackground, CarFinishBackgroundSelection, River_FindWaitingFormationMember, FootStage_ReverseCameraScroll and Presentation_CopyCreditsCharacter. Controller constants expose serial bit order, and Start now correctly names the probable trap action.

Fresh final byte-identical verification and reading-after refresh passed. Source identities and exact scope are recorded in ../../analysis/commentary-round-001/scope.json and final-verification.json. The full current-source readability gate is complete. Final editorial_audit remains pending and audit was not run. Whole-ROM classification remains 72.87%; 71,117 bytes stay Unknown. Semantic questions are in uncertainties.md and the existing redirect leads. ROM, map/state, toolkit and frozen source remain unchanged; all assets stay local.
