# Round 2 commentary for pass-002

The [previous commentary tree](../analysis/round-1/commentary/) was preserved before fresh preparation. The [baseline](baseline.json) and [state](phase1-state.json) now match pass-002. The [editorial review](editorial-audit.md) records the range comparison, corrected source references and full inventory checks.

Current-source readability is complete. The assembly covers title and password flow, duel, driving, interiors, six area banks, shop, arena, audio, engine services and all 16 physical graphics groups. Existing names still apply, including the three ScrollingNmi hooks and DmcRanges. Only the file overview and four Manual Data comments changed. [Uncertainties](uncertainties.md) preserve the unresolved return-byte interpretations and asset and gameplay limits. No deferred source ranges or new structural questions.

[Verification](verification.json) rebuilt the source byte-identically and the [reading copy](reading-after.asm) was refreshed. Assembly SHA-256 is e711fe49eb1dc0c08be5b254c87433ec775a01edeb2ef39a935974a802524700.

The [strict audit](audit.json) accepted all 1,220 regions and 1,694 units, rebuilt byte-identically again and refreshed the reading copy. Confirmed the reading copy contains the complete verified source. No editorial work remains.
