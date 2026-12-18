# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 completed on pass-002

Preserved the [round 1 commentary](../analysis/round-1/commentary/) and its audit before preparation. The [carry-forward check](../analysis/pass2/commentary.py) compared both frozen inputs, physical partitions, views, label locations and generated source. The only generated assembly differences were two image names already present in maintained source. The new scaffold retains all seven updated evidence fields.

Reviewed all 262,160 bytes across 460 regions, 333 distinct units and 587 fragments. All 615 code labels and 71 data labels are covered. No pending or deferred ranges. Updated [source](source/game.asm) and [inventory](review.json) explain the shared title image, independent raster schedules, frame clock wraps, ending index transfer from Y to X, house parameters and fixed-bank palette uploads. Image zero, alternate menu callers and some mixed resource meanings remain [uncertain](uncertainties.md).

[Verification](verification.json) and the [final editorial audit](audit.json) passed with byte-identical SHA-256 1f63803fc6d5f90cdd931a0d0f00a7fd12a131d9d73b96eea50dc61a78358472. Confirmed the refreshed [reading copy](reading-after.asm) includes the updated listing and symbols. Current map and state match the frozen inputs. No new structural question.
