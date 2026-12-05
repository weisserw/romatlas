# Final editorial acceptance — round 2

Accepted for full current-source readability and final editorial review. Supported `commentary.py audit`, independent `verify`, and refreshed `read` all pass on the final source. This is not whole-ROM structural completion: 24589/24592 bytes classified; physical [0x696,0x699), CPU [0xC686,0xC689), banks [0,1,0,1] remains honestly unknown. Its boundary explanation remains at source/game.asm:1443.

Reused the sound full-source review and scope assessment in analysis/commentary-round2/scope-assessment.json: 18 full-ROM scaffold entries and 363 meaningful units, all reviewed. No remaining readability backlog or pending editorial work. No mandatory whole-source reread or speculative research was substituted for this retained credit. Existing uncertainties remain in uncertainties.md; the serializer's normal cursor 0..58 contract does not prove overflow safety or caller capacity guarantees.

The concrete stale collision label at C6DD led to inspection of the current generated `_Loop` label family, immediate-load destinations, and zero/nonzero branch labels reached after comparisons. Checked destinations and incoming edges before renaming. Corrected 28 labels whose names implied unrelated RAM aliases, loops where the destination merely returns/continues, or a condition that was false for other incoming edges. Preserved useful explanatory prose and all source line numbers. Changes are identifier substitutions only; no instructions, constants, bytes, directives, data boundaries or map classifications changed. Exact substitutions and source locations: analysis/final-editorial/naming-changes.json.

Examples: C6DD sets the transition timer to $6D, with no collision access; E72E clears saved digit positions, with no music stream access; E741 hides emitted OAM bytes; DE9F queues operator tile records, with no score access; E02A/E0A9 emit PPU records, with no BCD workspace access. D54E clears ArithmeticPending after both matches and mismatches, so the former Nonzero name was misleading. CA6D checks the jump button after direction latch handling; its callers need not have a nonzero latch. These names now describe the shared destination rather than one predecessor's condition.

The first supported audit rejected `source/game.asm:1045`: the existing 381 review source links were phase-relative, while the audit resolves relative to source/. Normalized all to `game.asm:line`; kept review status, summaries, physical ranges and units intact. This was inventory metadata correction, not a toolkit bug. The next audit accepted all 18 entries/363 units and rebuilt byte-identically. Independent verification also passed, and read was refreshed afterward. No required check remains failed.

Final source SHA256: 02acbe9762c5f266c634e9d52843c3f2a525ebe76714506f09480f0cd9da03e2. ROM SHA256 remains 263e5e9602943cfcb28c4d4492375a0e103c1d46c6f641ffab4da6f1f8422b4a. Map/state/baseline SHA256 remains 4b375ca05c2255e9298f8c97d0f2097a4af53f3ca57389ea87a490ac7db01a7f. Machine-readable current identities, exact-substitution check, unchanged line count, reading/source agreement and audit/verification results: analysis/final-editorial/acceptance-evidence.json; supported outputs: audit.json and verification.json.

Prior artifacts are preserved in analysis/final-editorial/pre-edit/. Existing NES-001 remains the only documented toolkit issue, with its established workaround; this pass found no new toolkit bug or missing feature. No toolkit/input/map edits, structural research restart, archive execution, publication or cleanup.

## Source-linked corrections

The following locations are relative to commentary/source/. They remain valid because no lines were added or removed.

- [game.asm:1515](source/game.asm#L1515): `TransitionAt6e_SetTimer6d_C6DD`.
- [game.asm:1510](source/game.asm#L1510): `TransitionAt6e_AdvanceCountdown_C6D7`.
- [game.asm:3490](source/game.asm#L3490): `TransferPlayerFromAttachment_ResetPlayerMotion_D20E`.
- [game.asm:3759](source/game.asm#L3759): `BuildPlatformTilePattern_NextTileRow_D3AC`.
- [game.asm:4563](source/game.asm#L4563): `CountPlayerZoneContacts_NextZone_D7F6`.
- [game.asm:4760](source/game.asm#L4760): `CheckJumpContactFall_SetFalling_D91B`.
- [game.asm:5187](source/game.asm#L5187): `DividePlayerByOperand_ClearResultDigits_DB34`.
- [game.asm:5763](source/game.asm#L5763): `InitializeOperatorLayout_QueueOperatorTile_DE9F`.
- [game.asm:6017](source/game.asm#L6017): `QueueVictoryTargetPanel_QueuePanelRecord_E02A`.
- [game.asm:6087](source/game.asm#L6087): `QueueVictoryBlankPanel_QueueBlankRow_E0A9`.
- [game.asm:6246](source/game.asm#L6246): `SeedCalculatePlayerValues_NextPlayer_E199`.
- [game.asm:6277](source/game.asm#L6277): `ClearPlayerDigitsAndSign_ClearDigit_E1C5`.
- [game.asm:6942](source/game.asm#L6942): `SelectFirstOperandDigit_ResetSequenceCursor_E57E`.
- [game.asm:6935](source/game.asm#L6935): `SelectFirstOperandDigit_AdvanceSequenceCursor_E57A`.
- [game.asm:6938](source/game.asm#L6938): `SelectFirstOperandDigit_ReturnCategory_E57C`.
- [game.asm:7250](source/game.asm#L7250): `HideExerciseDigits_ClearSavedPosition_E72E`.
- [game.asm:7263](source/game.asm#L7263): `HideEmittedDigitOam_HideOamByte_E741`.
- [game.asm:7432](source/game.asm#L7432): `InitializeExerciseSourceSprites_SelectTypeFiveStart_E848`.
- [game.asm:7436](source/game.asm#L7436): `InitializeExerciseSourceSprites_DrawSourcePair_E84C`.
- [game.asm:8420](source/game.asm#L8420): `DrawExerciseOperands_DrawFirstOperandRow_EE06`.
- [game.asm:8567](source/game.asm#L8567): `DrawExerciseAnswerSlots_InitializeDigitCounts_EEE1`.
- [game.asm:2115](source/game.asm#L2115): `DecodePlayerControls_CheckJumpButton_CA6D`.
- [game.asm:2592](source/game.asm#L2592): `UpdateAttachedContactControls_CheckPrimarySupport_CD1B`.
- [game.asm:4035](source/game.asm#L4035): `ApplyPendingArithmetic_ClearPending_D54E`.
- [game.asm:5669](source/game.asm#L5669): `UpdateNumberPickupTimers_NextObject_DE10`.
- [game.asm:5923](source/game.asm#L5923): `GenerateTargetEquation_StoreDigitTile_DF9F`.
- [game.asm:6635](source/game.asm#L6635): `UpdateExerciseMovingDigits_MoveOnAlternateFrames_E3D1`.
- [game.asm:7845](source/game.asm#L7845): `DrawExerciseAnswerDigit_UseDigitPosition_EAAD`.
