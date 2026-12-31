# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Round 1 pass-001 in progress. Baseline prepared byte-identical. Fixed bank fifteen annotations in notes, pending integration and checking. Remaining banks 0–14 and all data, aliases, reading and verification.
Handwritten routine and stage explanations now cover all executable banks in notes, including shared historical fragments. Pending symbol integration, data notes, review and verification.

## Round 1 pass-001 handoff

Current-source readability complete. Reviewed all 601 scaffold intervals including the 16 unknown intervals totaling 19 bytes. The [inventory](review.json) includes 1,510 unit records split at physical region boundaries. All 17,892 instruction starts agreed with the saved flow index. The listing covers 37,332 code and 224,809 other classified bytes. [Named operands](source/names.inc) distinguish physical bank uses and local RAM roles. Branch targets are symbolic except for unresolved historical transfers. [Uncertainties and redirect comparisons](uncertainties.md) retain the limits on historical calls, shared data boundaries and handler state. No incoming or outgoing lead IDs. Final editorial audit remains pending.

Checked the [reading copy](reading-after.asm) for complex stretches and refined shared scratch aliases, DMC staging, independent no-op entries, selected branches and the scheduler frame. Representative buildable source locations follow.

* [ResolvePage and ResolveBlock](source/game.asm#L498) scale page and block IDs, cache attributes and resolve tile rows.
* [DecodeEvent](source/game.asm#L3693), [LoadSample](source/game.asm#L3810) and [OutputSample](source/game.asm#L4684) distinguish command, note and sample paths down to the DMC start register.
* [Spawn threshold and allocation](source/game.asm#L16778) compare coordinate bytes separately, search eight slots and advance even on exhaustion. [DispatchObject](source/game.asm#L17027) chooses one of two tables in bank twelve.
* [MoveByHeading](source/game.asm#L20528) resolves the packed component pair, exchanges axes and propagates coordinate carries. [QueueStaffLine](source/game.asm#L19223) connects the 24-byte source stride to a two-row destination stride and negative sentinel.
* [RunReadyTasks](source/game.asm#L24517) and [StartTask](source/game.asm#L24588) show stack swapping and return-word order across yields.

Fresh [verification](pass-001-verification.json) was byte-identical and the reading copy was refreshed after the final edits. The local editing scripts and specifications refer only to this frozen baseline. Do not replay them against later sources.

### Round 1 follow-up

The debug panel's selector latch aliases the gameplay target list head. [First selector](source/game.asm#L7400) and [second selector](source/game.asm#L7918) now show how a held advance button suppresses the reverse test, how releases rearm each direction, and why only the hardware shadow gets the CHR base. [Pose controls](source/game.asm#L7271) and [spawn controls](source/game.asm#L8026) use per-slot held bits. Rechecked aliases for demo input versus ownership, icon row addresses, sprite slot counts, scene flags and credit termination. Refreshed review locations, verified byte-identical and inspected the new reading copy. No structural change.
