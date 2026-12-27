# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 complete for pass-001b

Reviewed all 886 code regions, 22 data regions, 16 CHR images and one padding region. The 112 unknown spans have boundary notes. No pending current-source ranges. The 370 named units include 346 routines or major blocks, with 653 further named branch and jump targets in source. Grouped contiguous code across evidence boundaries while preserving physical offsets in review.json. Verified source locations for all units. Final editorial audit remains pending.

Highlights include DecodeAnimation and FinishCommand sharing a stacked size, ReadControllers taking stable samples, TestActorOverlap using reflected dimensions, and BindStageMap separating map and graphics banks. Bank 12 and 13 share an entry address for ScanDuelTargets and BuildSprites. Read aliases describe the consumer and do not establish table extent. The meaning of less common mission commands, actor subclasses and several display transitions remains uncertain. See uncertainties.md.

Fresh [verification](verification.json) succeeded byte for byte. Refreshed [reading copy](reading-after.asm). No changes to input, map, state or toolkit. For future carry, analysis/c1notes and c1contexts key the wording and temporary aliases by bank and routine. c1branches follows the sorted target order of this snapshot only. Reconcile branch destinations by physical offset in the reviewed source before any carry. The one-time editing script analysis/c1.py is snapshot-specific and must not be run on later source.
