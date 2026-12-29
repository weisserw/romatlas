# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 commentary handoff

All 429 regions and 887 review units are covered, including 7,391 instructions, 166 inline records and all four CHR pages. Input [pass-001](../maps/pass-001.json) has no structural gaps. No earlier commentary existed. No readability work deferred. Classification and execution evidence remain separate. See [uncertainties](uncertainties.md) for the unresolved interpretations. No structural change requested. Final editorial audit remains pending.

Checked the [reading copy](reading-after.asm) against representative paths in [source](source/game.asm).

* [DecodeTerrainRow](source/game.asm#L3619) through [ReadTerrainRun](source/game.asm#L3731) explains bit order, dictionary, sparse patch and run bounds. [ExpandTerrainRow](source/game.asm#L5079) links the result to tile and attribute staging.
* [Initializer directory](source/game.asm#L11374) links all 38 types to task entries. [InitializeActor](source/game.asm#L9444) identifies spawn and image fields. [TriggerHitResponse](source/game.asm#L9144) exchanges continuations through [ExchangeActorReturns](source/game.asm#L3032). [ConvertToPickup](source/game.asm#L6041) shows a callback returning to motion with changed collision state.
* [ResumeTask](source/game.asm#L9906) and [SleepTask](source/game.asm#L9955) separate hardware stack ownership from the task's stack. [RunMotion](source/game.asm#L10740) explains how inline signed steps, scaling, underflow and exit interact.
* [UpdateAudio](source/game.asm#L11536), [ReadSoundToken](source/game.asm#L11854) and [CallSoundStream](source/game.asm#L12029) cover voice arbitration, pitch, duration, envelopes and local returns.

[Verification](verification.json) passed after the main naming batch, after correcting a temporary pointer alias mismatch, and on final source. Rebuilt ROM SHA-256 25658bb31bcb41ca5d4472f7d5443bca135596b8b74347253f13f5c06367522e. Reading copy refreshed. No toolkit issues found. Preserve the maintained source directly. The one-off editing scripts under analysis/r1 were for this frozen initial source only.

### Dispatch correction

[DispatchMotion](source/game.asm#L10520) indexes the table with the unscaled fetched byte. ASL shifts $00 separately. Review summaries and uncertainty notes now distinguish aligned offsets from proven use. The frozen phase-one evidence is historical and superseded by the [investigation record](../analysis/investigation.md). The sound dispatcher and all analogous memory shifts were checked. Fresh byte-identical verification passed and the refreshed reading copy was checked. Review coverage remains 429 regions and 887 units.
