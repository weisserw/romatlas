# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

- `OutsideGuardRange` at CPU $BFF0 and `CheckIndoorDistances` at $C001 share an absolute-difference calculation. The ADC immediate spans file $C00F and $1C010 in the [4/6/7,5,14,15] windows. Both are raw, unknown records. See [NES-01](../analysis/toolkit-issues.md) and [bounded reproducer](../analysis/d1/split.py). The [redirect review](../analysis/redirect/r1/review.md) confirmed that every view must decode a complete instruction in physically contiguous bytes. Reopen if the toolkit gains linked instruction spans.
- The working names Boost and AuxiliarySwitch describe the speed multiplier and the other cockpit toggle. Boost may correspond to TURBO. Auxiliary lowers engine volume and prevents latching a low approach. The contact groups match INFILTRATOR and OVERLORD, with an additional random rejection check. Individual affiliations remain unclear. The weapon names distinguish trajectories, consumed counters and matching threat types. Horizontal and vertical drift, room transitions and guard checks are static readings, without a claim of a naturally completed campaign.
- Reviewed the actor, stream, tile and audio consumers alongside the data references and earlier annotations. Some bulk image and audio runs have no item-by-item boundaries. Engine playback strides by two. Skipped bytes have no established independent field meaning. Sequence four runs into sequence five and both stop at the same sampled zero. In CHR set seven the first four pages are selected by the mission variant table. The role of the remaining patterns is uncertain.
- `CheckPassword` starts its backward scan beyond the four alphabetic groups in `MissionPasswords`. The four FF bytes cannot match the selectable letters. The fill boundary remains intact.
