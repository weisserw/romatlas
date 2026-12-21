# Round 5 commentary for pass-005

Both frozen inputs changed. Preserved [Round 4](../analysis/round-5/commentary/) before preparation. Compared generated assembly, physical boundaries, views and evidence. Only three generic data ranges changed. Updated their source notes and retained the five separate unknowns. [Review](review.json) and [link checks](check5.py) cover 3,623 code regions (120,771 bytes), 2,600 data regions (665,672 bytes including header), five unknown bytes and 7,526 units. No classified readability work deferred. The final audit result appears below.

[Assembly](source/game.asm) incorporates 325 routine revisions with matching names, references and summaries. IncrementSceneCounter carries at ten and uploads the same two-tile buffer to adjacent columns. AimAfterNearbyScan distinguishes the three-slot search from the fixed target. CapturePlayerSubstate preserves the full substate and returns a threshold flag separately. Reviewed related branch labels, linked fields, movement, timed contact, script changes and older formulaic entries. [Limits](uncertainties.md) include uncertain script fragments and natural ranges. Helpers depend on the exact prior scaffold and should not overwrite later edits.

[Renames](verification-renames.json), [helpers](verification-helpers.json) and [fresh verification](verification-round5.json) matched input SHA256 b0d74f4270ad5855f10224c460956f6dfe41d6673a38262ad0d37aa9ce103dd5. Refreshed [reading copy](reading-after.asm). No new [toolkit findings](../analysis/toolkit-issues.md). NES-01 remains nonblocking.

## Final editorial review of pass-005

The map and state match both frozen inputs. Reused the Round 5 review and checked all inventory links with [check5.py](check5.py). All code unit names resolve in the assembly. A suffix scan found action IDs, room and record numbers and immediate values, with no address suffix requiring correction. Kept the [five unknowns](uncertainties.md) after [R5](../analysis/redirect/r5/handoff.md). No classification changes or deferred source ranges.

At file $78E46 and $76259, command $D0 targets $78B24 in bank 60 and $763D2 in bank 59 respectively. Both callbacks return A unchanged to ScriptNative. Replaced the misleading transfer names with KeepSceneScriptResult and KeepSpawnScriptResult. Compared isolated returns against inline operand lengths, branch targets and dispatch vectors. Named the shared reserve exit and distinguished fifteen update hooks, dispatch handlers and routine exits. Updated source notes, references and [review summaries](review.json).

The final [toolkit audit](audit.json) passed for all 6,228 regions and 7,526 units. It rebuilt the ROM byte-identically against the input SHA256 above and refreshed the [reading copy](reading-after.asm). Both callback names were checked in that copy. Editorial acceptance is complete. Whole-ROM classification remains incomplete.
