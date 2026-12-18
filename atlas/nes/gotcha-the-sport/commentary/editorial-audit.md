# Final editorial review · pass-001

The [inventory](review.json) covers all 65 regions and 340 units. The source retains the fixed PRG context and separate CHR banks. I checked direct call labels for opening comments, searched for address-derived suffixes and raw memory aliases, and matched the unit locations to their named definitions. Targeted reading covered reset, the foreground and NMI handshake, actor motion, skill settings, sound parsing, detached loaders and stage data. The existing full review stands outside the affected passages.

The [redirect checks](../analysis/redirect/r01-static/handoff.md) resolved several details. LoadSkillParameters seeds horizontal indicator limits. The two actor delays use difficulty directly and share a boundary byte. The travel calculation combines clock digits and can wrap its index. NMI clears the return latch after strip transfer. I clarified these mechanisms and recorded shared envelope entries, actual sound command use and the three-byte snow suffix. Review locations follow the edited source.

The [audit](audit.json) passed with a byte-identical rebuild and refreshed [reading copy](reading-after.asm). See [uncertainties](uncertainties.md) for the limits of the optical and audio evidence. The frozen map and stock checkpoint are unchanged.
