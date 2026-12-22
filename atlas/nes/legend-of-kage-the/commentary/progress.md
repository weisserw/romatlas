# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 complete on pass-001

All 95 scaffold entries now have source locations and reviewed units. Checked 321 code and 308 data units against their labels and contiguous physical coverage [0,49168). All 1094 distinct direct control destinations have names. No deferred ranges. [Inventory](review.json) retains the phase-one scaffold and pending editorial gate.

[Source](source/game.asm) covers the foreground turn exchange, NMI guard, signed motion, terrain tests, HUD rotation, actor and attack state, sprite piece format, six audio records and both map expanders. RAM and hardware operands now use symbols. Word directories link the sprite layouts, sound records, palettes and maps. Residual binary includes retain local storage, especially where readers share bytes. See [uncertainties](uncertainties.md) for the room bias, gameplay and overlay questions.

Fresh [verification](verification.json) rebuilt byte-identically from source. Refreshed [reading copy](reading-after.asm). Baseline, store and current map still agree. No structural changes, open classification ranges or new lead IDs. Final editorial audit reserved for acceptance. The local analysis/comment1.py records the one-time source transformation from before and must not be replayed over subsequent edits.

## Final editorial acceptance on pass-001

[Redirect r1](../analysis/redirect/r1/notes.md) resolved the HUD bound, decoder endpoints, nominal overlaps and rescue-to-combat gates. Updated the affected units in place. All 95 regions and 629 units passed [audit](audit.json) with byte-identical verification and refreshed [reading copy](reading-after.asm). See [editorial findings](editorial-audit.md) and [remaining uncertainties](uncertainties.md). No outstanding ranges or new structural leads.
