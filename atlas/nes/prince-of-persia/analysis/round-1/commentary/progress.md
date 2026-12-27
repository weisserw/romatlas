# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 commentary complete for pass-001

The [source](source/game.asm) and [reading copy](reading-after.asm) cover 31,106 code bytes and 99,981 data/header bytes. All 852 scaffold entries have source references and reviewed summaries in [review.json](review.json). The 597 named units are split at evidence boundaries into 1,138 records. This includes one explained unknown byte. No classified range is deferred. Final editorial audit remains pending.

The listing groups contiguous source by physical bank with machine-readable boundaries retained in review.json. Examples include the distinct $b23f helpers LoadPhaseStep and TickGameClock, the script cursor and command table in InterpretActorScripts, the phase vector in DispatchScreenPhase, split music pointers and channel masks, and the temporary mapper selections in HandleVBlank. RAM names describe established uses and branch labels indicate conditions or effects. See [uncertainties](uncertainties.md) for remaining meanings and structural checks.

[Fresh verification](verification.json) passed byte-identically after the final source edits. ROM SHA-256 072e443618846788c112ff8a454f89427314ba5931d36479146f47d0184a3181. Source SHA-256 fea4314f8cb1fe5ecada3f033f8583ba651445ea0d10a814d7f6db60f3829d74. Refreshed reading-after.asm. Both frozen inputs match the current map and state. No new toolkit issues.

## Final editorial acceptance after redirect-001

Pass-001 map and state unchanged. Reused preceding review credit and checked the [redirect evidence](../analysis/redirect/r1/results.md). The [updated uncertainties](uncertainties.md) explain the room-scanner gate, stage-exit timer, clock, sword encounter and isolated return candidate. Corrected shared RAM names, password rejection polarity and digit fields, effect priority and stream index, animation offset and carry handling. The first naming check flagged a literal-derived branch ending in Add0. Its replacement describes the carry into the script page.

[Final audit](audit.json) passed all 852 entries and 1,138 unit records. [Verification](verification.json) is byte-identical and [reading-after.asm](reading-after.asm) refreshed. Current game.asm SHA-256 a095ecb45fe0d8927705f3fb145e8b0bf221903ba0ea88fe8d6ee6ff4512c8c3 supersedes the earlier commentary hash. No deferred editorial ranges or new toolkit issues. Structural completion remains blocked on [0x1471F,0x14720).
