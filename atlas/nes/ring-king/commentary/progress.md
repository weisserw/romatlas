# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass-001a

Full current-source commentary complete for the header, PRG banks 0–7 and CHR groups 0–7. The [review inventory](review.json) has 828 reviewed regions covering 131,088 bytes, with 707 named routine, block and data units split into 1,199 physical spans. All span lengths and source locations checked. No deferred classified or unknown ranges. Final editorial review remains pending.

[Reading copy](reading-after.asm) and [symbol definitions](source/symbols.inc) document turn and movement gates, score carries, action timing, controller sampling, scene dispatch, menu and bracket transitions, passwords, RAM overlays, sound, graphics transfers and sprite expansion. The word tables expose their destinations. [Uncertainties](uncertainties.md) records bank aliases and branch edge cases for redirect.

Initial and revised byte comparisons passed. [Handoff verification](../analysis/c1/verify.json) confirms the original SHA-256. [Reading copy refresh](../analysis/c1/read.json) succeeded. Local working annotations and the one-time source transformation under analysis/c1 are historical records of this pass only. Running the transformation again would overwrite subsequent edits. No toolkit or ROM changes.

## Final editorial acceptance · pass-001a after redirect 1

[Final audit](../analysis/c1/final-audit.json) passed on 828 reviewed regions and 1,199 physical review spans representing 707 distinct named units. All 131,088 bytes covered. The [fresh verification](../analysis/c1/final-verify.json) and audit rebuild both matched the original SHA-256. The [reading copy](reading-after.asm) was [refreshed](../analysis/c1/final-read.json). Earlier pending statuses above record the original phase boundaries and are superseded.

Integrated the [redirect evidence](../analysis/redirect/r1/report.md) for rise sequences, DMC overlaps, defense comparison, pickup effects, bracket and ranking outcomes, copied menu and NMI selection. Preserved assembly line positions, normalized higher and lower fighter pointer names, clarified paired judging transfers and checked that every inventory unit still maps to a source label. Reviewed source locations and span totals against the unchanged scaffold. No outstanding editorial gaps. [Remaining interpretation limits](uncertainties.md) include natural selection of the copied menu, natural defense equality and scene-dependent artwork. Historical scripts under analysis/c1 were one-time local edits against earlier versions. Preserve the accepted source directly.
