# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 • pass-001

- Addresses inside comments are CPU addresses unless marked physical. The low window changes in 16 KiB pairs. For example, the sound and actor entry points both execute at $8000 with different selectors. Context in the review inventory gives the effective physical 8 KiB banks. A null low pair is the fixed-window view with the lower slots unspecified.
- The normal audio stream has twenty command entries and no bounds check. Physical $002DF–$002E1 resembles the preceding operand-skip handler. The interpreter enters handlers with X restored and Y one byte past the command. Compare that continuation contract independently of proving a stream selects this candidate.
- The two-tile test pushes status only after the left tile. Physical $0AAC2–$0AAC4 resembles a third balanced exit forcing carry set. Compare the complete set of possible results with the already classified exits. Natural selection remains unknown.
- Physical $1F1F3 and $1F728 are each a single $60. The coordinate helper already returns before the former, while the four pickup arrays end exactly before the latter. Look for split pointers and target-minus-one references including alternate entries. See the [investigation ledger](../analysis/investigation.md) for proposed checks.
- Quest phases, actor profiles and some item names retain mechanical meanings. The Sphere and Abbot path uses the edited route in [gameplay notes](../analysis/gameplay.md). Natural access, other class identities, the interpretation of each saved bit and original stream names are unresolved. In the sound bank, option bit five and the header parameter copied to VoiceParameter have no established audible effect.
- The graphics, dialogue and actor windows are partitioned at known indexing bases. Aliased and biased operands need not identify independent physical tables. A negative marker or an indexed start does not prove that every preceding byte is in active use. The middle fifteen bytes between the nearby and topic scans and the cartridge trailer fields remain generic.
- GetActorCell's alternate entry, appearance-space test and some empty hooks have mechanical explanations without claims of ordinary execution. Restored cursor and register names describe the active use of shared bytes. The quest and reward wording records local effects and does not identify a full story progression.
