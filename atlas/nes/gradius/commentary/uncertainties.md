# Commentary uncertainties • pass-002

The map now records these four single bytes as Manual Data by user authorization. The category does not establish a format, a consumer or an execution path.

[Rejection review](../analysis/redirect/001-returns/review.md) and [primary evidence](../analysis/redirect/001-returns/audit.txt) cover four isolated $60 bytes in fixed PRG bank zero. The review used the [pre-editorial reading copy](../analysis/redirect/001-returns/commentary-input/reading-after.asm). Look up the same labels in the current source for subsequent edits.

- Physical $03F3 and $044E follow the existing returns from division and the indirect clear. The terminating counter and wrap tests select the earlier exits. No independent stack setup or dispatch target reaches the extra bytes.
- File $08A7 follows two screen pointers. The two six-word lists expand to 2,304 and 1,024 PPU writes without using a trailer. The apparent pointer in the title stream consists of literal tile codes.
- File $08C5 follows four HUD targets. The masked phase cannot select another word and the dispatcher consumes its own return address. IdleActor is a separately anchored return after a different table, with a branch and two explicit handler slots.

These placements still permit spare returns or separator bytes. A supported control transfer or an independently established separator convention could distinguish the roles. No current evidence identifies either role uniquely.

## Gameplay and formats

The [assisted continue replay](../analysis/redirect/001-returns/continue2.json) confirmed the ten matching button edges and restoration of three lives. Clearing both pulse-one request and ticks, plus the state timer, bypassed the wait. Normal wait timing remains untested. The [stage-five replay](../analysis/redirect/001-returns/segments.json) at page twelve advanced the wave delay to 39 and observed the owner and chain handlers on the resulting wave.

CheckStageExit can increment the stage before a fast scroll and again through EnterNextStage. Four qualifying stage-one emitter destructions, the stage-two core elapsed window, or ten wall destructions can arm that path. The conditions are established statically. No natural warp was observed.

Some preset and motion helpers lack a known caller. Several actor planes double as counters, velocities and tile addresses. StageGraphicsData and AudioSequences have documented consumers but individual shared record boundaries remain open. Upper pitch indices could read across the audio directory boundary. The FF suffix may include a final stream stop.
