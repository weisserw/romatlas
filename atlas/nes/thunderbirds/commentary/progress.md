# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 — pass-001 commentary complete

Prepared from the verified current state, preserving before/, phase1-state.json, maps, evidence, original cartridge and generated pass. Reviewed the entire classified source covering all 604 regions, including 535 code regions (21,821 bytes) and 69 data regions (240,339 bytes). The [review](review.json) keeps every scaffold entry and indexes 611 distinct physical units. Where a function spans multiple provenance regions its full extent and start recur in those records. Fixed units use null low slots when the high pair alone is required. No readability ranges deferred.

The source now names direct targets and handler entries, hardware, contextual RAM, slot fields, command values and tables. Stage notes and directory summaries cover rendering, object and weapon variants, audio, mapper and NMI, scene control, dialogue, scrolling, spawners, contact and terrain tests. Ambiguous data retains its bounded interpretation. [Remaining questions](uncertainties.md) include the buffered numeric substitution and natural late-game selection.

### Reading checks

- [ComposeMovingSprites](reading-after.asm#L714) follows the priority slot and overlay through the rotating budget, wrap and unused sprite cleanup. [QueueColumnTile](reading-after.asm#L1393) shows transfer backpressure, eight-row traversal, zero cells and masked updates to the packed shadow.
- [HoldScrollPatrol](reading-after.asm#L6340) separates waiting, firing and four-pixel axis steps. [ParseVoiceCall](reading-after.asm#L8143) preserves destination and return words across a voice-specific phrase stack.
- [DispatchSceneCommand](reading-after.asm#L10446) shows ordinary versus extended commands and a synthetic return to RunSceneFrame. [DrawDialogue](reading-after.asm#L11304) follows the selected word, nametable address, clearing and paced or line-buffered output.
- [PackCollisionRow](reading-after.asm#L13641) maps threshold bands to pairs, retaining even classes for spawns. [ReadTerrain](reading-after.asm#L15557) reverses the packing after clipping and scrolling. [RunMissionStream](reading-after.asm#L14139) distinguishes the next map ID from chained wave commands.

Inspection led to corrections for overlapping text/digit, scroll, slot and sound scratch variables, symbolic return addresses, field/stride operands and explanations of clipped, repeated and asymmetric paths. [Verification](verification.json) passed after the edits and the reading copy was refreshed. ROM SHA-256 dd4bad43b11ad8a1c9835e6f7ee9899c56a5befe5a4a2f47aa222dbc484fed42. The human editorial acceptance field is pending for final review. No final audit performed.

## Final editorial acceptance after round 1 redirect

Pass-001, map and phase-one state unchanged. Reused the earlier review and the coordinator's four reading checks. Integrated [redirect evidence](../analysis/redirect/r1-check/review.md) in the local listing and reconciled all affected unit summaries and line references.

- [ContinueEntry](reading-after.asm#L8532) through [ShowContinueFields](reading-after.asm#L8581) distinguish cursor positions, byte arithmetic, meter-width bits, progression and equipment masks, consistency guards, zero-pair route and timeout charges. The 24 new script boundaries all land on commands in the complete decoder walk.
- [MarkerRequirements](reading-after.asm#L10335) separates actual mission scenes from launch scenes. [FinalBriefing](reading-after.asm#L8642) leads through FinalLaunch to [FinalMissionScript](reading-after.asm#L8632). The success sequence remains conditional.
- [TestFastNumber](reading-after.asm#L11708) explains the stack and digit alias, including why there is no observed plus-token path. The dialogue renderer now names its indexed speaker marker separately from the equipment alias. [GameOverMessage](reading-after.asm#L15672) explains the cursor after the final terminator.

No pending source ranges or unresolved editorial findings. The [final audit](audit.json) passed with all 604 regions and 985 reviewed unit references representing 636 distinct physical units. The additional 25 units split the script and marker data without changing classification. Rebuild was byte-identical to the original 262,160-byte image. Reading copy refreshed by audit. Source SHA-256 c441e2095cc2208a99a33e039dbaf72632a25b865aa9a60e9525e650602facd7. The [uncertainty record](uncertainties.md) preserves limits on reachability and content attribution.
