# Commentary uncertainties

## Round 3 • pass-003

- R01-A/B are now Static alternate exits. No normal stream command or tested tile branch selects them. See [independent checks](../analysis/pass002-check.txt).
- R01-C/D remain unknown at physical $1F1F3 and $1F728, reading lines 19752 and 20618. The [rejection review](../analysis/redirect/r01-exits/review.md) found no selecting transfer or discriminating data layout. Reopen on evidence of another caller, stack contract or layout.
- Addresses inside comments are CPU addresses unless marked physical. The low window changes in 16 KiB pairs. For example, the sound and actor entry points both execute at $8000 with different selectors. Context in the review inventory gives the effective physical 8 KiB banks. A null low pair is the fixed-window view with the lower slots unspecified.
- Quest phases, actor profiles and some item names retain mechanical meanings. The Sphere and Abbot path uses the edited route in [gameplay notes](../analysis/gameplay.md). Natural access, other class identities, the interpretation of each saved bit and original stream names are unresolved. In the sound bank, option bit five and the header parameter copied to VoiceParameter have no established audible effect.
- The graphics, dialogue and actor windows are partitioned at known indexing bases. Aliased and biased operands need not identify independent physical tables. A negative marker or an indexed start does not prove that every preceding byte is in active use. The middle fifteen bytes between the nearby and topic scans and the cartridge trailer fields remain generic.
- GetActorCell's alternate entry, appearance-space test and some empty hooks have mechanical explanations without claims of ordinary execution. Restored cursor and register names describe the active use of shared bytes. The quest and reward wording records local effects and does not identify a full story progression.
- R02-E corrected. [Split tables](../analysis/pass003-check.txt) show no selection of AlternateReplayReturn at physical $1EE90. The parallel live layout supports a possible no-op there. No known caller establishes execution.
