# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 • pass-001

Reviewed the full physical range [$0000,$A010) against the fixed NROM layout, including all 8,904 instructions, header, data, text, dispatch tables, hardware vectors, fixed CHR and the single unresolved byte. [Review](review.json) records 351 scaffold entries and 376 units. No classified range deferred. [Uncertainties](uncertainties.md) keeps interpretation limits separate from the one structural question for redirect. Editorial acceptance remains pending.

[Source](source/game.asm) uses named RAM and hardware operands, field aliases for indexed records and temporary state, symbolic dispatch words and condition-specific branch targets. [Reading copy](reading-after.asm) checks followed these paths, with line numbers in the buildable listing.

* [StepVoice](source/game.asm#L1309) restores the script stack, updates decay or consumes commands, unpacks note duration and pitch and saves register shadows and cursor.
* [UpdateBout](source/game.asm#L2966) selects active records, routes drawing and input, tests contact and state transitions and requests NMI work. [TryContact](source/game.asm#L4228) explains alignment and ownership.
* [Edge landing](source/game.asm#L7776) and [resolution](source/game.asm#L7984) trace asymmetric displacements through action flags, boundary transitions and power costs. Corrected complemented offsets, including 24 becoming −25, across hold paths.
* [Hold frames](source/game.asm#L10400) select owner and order, multiply a frame ordinal by five and distribute flag-controlled pattern adjustments. [Composite drawing](source/game.asm#L11941) then consumes flip masks and emits eight OAM cells in a tall or wide arrangement.
* [Movement](source/game.asm#L12337) establishes overlap intervals before direction dispatch. [Pad decoding](source/game.asm#L13871) shows the priority for opposing and diagonal inputs. [Text drawing](source/game.asm#L14050) follows the biased stream through row advances and scroll restoration.

The reading check also caught register constants accidentally interpreted as addresses and scratch fields used for different purposes. Corrected those names and reviewed both directions of role-dependent paths. The [latest verification](verification.json) rebuilt all 40,976 bytes identically after the repairs. Reading copy refreshed. Helpers in this directory are local editing records for this baseline only. Do not replay them over later edits.

## Final editorial acceptance • pass-001

The frozen map and state match current pass-001. Reused all reviewed ranges. Reconciled the [title shortcut](source/game.asm#L2454), [outside setup](source/game.asm#L2840), [rank thresholds](source/game.asm#L3346), [tag bounds](source/game.asm#L4675) and [exchange](source/game.asm#L4932) with the [route evidence](../analysis/gameplay.md). Checked button, owner and palette symbols, the hold arithmetic, and the [sprite mask limit](source/game.asm#L13505). The [interrupt tail](source/game.asm#L14160) records the ambiguity after redirect's negative entry and header tests. See [remaining uncertainties](uncertainties.md).

The [final audit](audit.json) passed for all 351 entries and 376 units, including byte-identical reassembly. Verified the refreshed [reading copy](reading-after.asm) against all 14,196 source lines and checked every unit's label at its recorded location. Historical draft helpers predate these targeted changes. The buildable source and review inventory are authoritative. No pending editorial issues or toolkit defects identified. Structural classification remains incomplete by one byte.
