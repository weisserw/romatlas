# Pass-002 commentary complete

Preserved [round 1](../analysis/round-1/commentary/progress.md) before preparing. The state and map both added just R1-A/B. Compared the generated baselines and matched unchanged review entries by physical range, kind, views and evidence. Only the four-byte inclusion changed in assembly. Carried reviewed prose and names, checked the full inventory, adjusted downstream line references, inspected the spawn and roster dependencies and revised R1-C. All 731 entries and 401 distinct units reviewed. No readability ranges deferred.

[RequestPhaseActor](source/game.asm#L15332) now derives its split pointer from PhaseActorSpawn. DecodeActorSpawn names the leftward adjustment and kind mask. [Limitations](uncertainties.md) include PhaseRosterZero and the three remaining unknown bytes. [Verification](pass-002-verification.json) byte-identical, [reading copy](reading-after.asm) refreshed. Editorial acceptance pending. The local comment2.py migration records the initial carry only and must not be rerun over subsequent edits.

## Final editorial acceptance

[Editorial review](editorial-audit.md) accepted all current source. Named boss list pointers and roster selection, clarified the wrap condition, and retained R1-C as an explained unknown. No deferred readability work. Final audit passed with a byte-identical rebuild and refreshed reading copy. Classification remains incomplete by three bytes.
