# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 · pass-002 · current-source review complete

The state and map changed together. Preserved [round 1](../analysis/round-1/commentary/progress.md) intact before preparation. Checked the frozen assembly diff and [supported changes](../analysis/d2/checks.txt). The [local migration](../analysis/commentary-2/carry.py) checks physical identities and evidence, updates source locations and replaces the affected inventory records. Reuse only with the exact pass-002 baseline.

[Inventory](review.json) covers the header and all 16 PRG and 16 CHR banks through file offset 262160 exclusive. Reviewed 1,145 entries and 1,710 unit records including fragments and alternate entries. All 966 code regions have units. The 27 data entries without separate units are repeated state words, uniform runs and unresolved stepped material with boundary notes. Checked source locations and coverage throughout. All direct transfers are symbolic. No classified source deferred. Final editorial audit remains pending.

In [game.asm](source/game.asm), InitDrag and PrepareMenuObjects now refer directly to DragObjects (10076) and MenuObjects (24318). Each word identifies the frame table, followed by lower CHR and two OAM limits. CompareSeven (19474) returns flags from both paths. EffectVectors entry twelve returns through ReturnWithVolume (19632), also the first control byte read by preset eleven. KeepEnvelopeLevel (19658) and MaxLevel share the BIT operand. See [uncertainties](uncertainties.md) for both residual bytes and remaining semantic limits.

Verified the edited batch and verified again after naming the embedded load bytes. [Fresh verification](verification.json) matched SHA-256 210ebd9ddf4134926301ebf539ee20abc805255cd681747f3f73abfe831e2dd3. Refreshed the [reading copy](reading-after.asm). [Toolkit report](../analysis/toolkit-issues.md) has one missing feature NES-001 and no new blockers.

## Final editorial acceptance · pass-002

[Editorial findings](editorial-audit.md) supersede pending status above. [Final audit](audit.json) passed on 1,145 entries and 1,713 reviewed unit records. Fresh rebuild matched original SHA-256 210ebd9ddf4134926301ebf539ee20abc805255cd681747f3f73abfe831e2dd3. Source SHA-256 1ea2a030fd5a96da274e3767dfe454e58009233991728719b0fdd1ed8b25abfb. The audit refreshed reading-after.asm. The two physical unknowns remain unchanged.
