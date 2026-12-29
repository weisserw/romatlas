# Round 1 redirect · r1-tails · incomplete

Checkpoint [pass-001](../../../maps/pass-001.json) b0c95f3d and [reviewed source](../../../commentary/source/game.asm) 995bee56 unchanged. No classification edits. Current readability complete per [commentary gate](../../r1/commentary.md), final audit pending. [Plan](plan.md) · [exact complement and primary comparisons](audit.txt) · [structural and rejection review](review.md) · [persistent leads](../../leads.json).

ROM classification: 100.00% (262152 / 262160 bytes classified; 8 bytes unknown).

No incoming lead IDs. Return **snow-slot-tail** and **snow-phase-tail** as one batch for independent static review, six proposed bytes, zero accepted during redirect. Physical offsets are hexadecimal, end excluded. All gaps fall within PRG. Counts per bank remain [unchanged](../../r1/banks.md).

| File | CPU / effective 8 KiB slots | Map neighbors | Disposition |
|---|---|---|---|
| $00240..00241 | $8230 [0,1,14,15] | 19 / 20 | pulse-return blocked. Repeated music record explains raw words. |
| $16251..16254 | $A241 [10,11,14,15] | 751 / 752 | snow-slot-tail ready. Compare $A285/$A32A and valid X / caller return. |
| $1EF63..1EF66 | $EF53 [10,11,14,15] | 1094 / 1095 | snow-phase-tail ready. Compare $EEAC/$EEE9/$F005 against $3C phase contract. |
| $1EFC5..1EFC6 | $EFB5 [10,11,14,15] | 1100 / 1101 | round-return blocked. Phase 9 begins at $EFB6. |

No claim of actual entry to any gap. The two singletons lack a distinct operation or data pattern. No supported further selector, copy extent, alignment series, or alternate stack continuation identified. Wider secondary command masks, uncertain animation identities and the packed CHR, course and sound assets supply no established transfer or overlapping extent. These uncertainties do not justify arbitrarily forcing execution. See the review before reopening. If both proposals survive, two bytes remain unknown.

[Toolkit report](../../toolkit-issues.md) has one confirmed documentation/input-validation bug NES-001, zero suspected bugs or missing features, no blocker. Use the complete buttons array with port 1.

## Extra progression checks

[Replay](phases.py) via run.py serve from emulator.start matched park, action4 and wave RAM exactly. New [scenario rows](../../scenarios.json) use the prior route notation. With PYTHONPATH=analysis/r1, set REPLAY_DIR to a new attempt folder if replay becomes necessary. The approach reuses scenario inputs without tracing. Power snapshot precedes edits, action4 restored for failure, power restored at end. All patches in internal RAM [12,13,14,15], panel handlers [10,11,14,15]. JSON contains each input and resulting state plus phase, or edit and pre-edit state, aggregate summary, and selected instruction rows [file, CPU, banks, hits] for panel code and candidate starts. No aggregate drops. Trace on starred steps only, capacity 0, frame calls at most 90000000 ticks and 120000 ms each.

[Third](third.json) reached $EFB6, $EFD9, $F005 and $F008, ending at phase 11 after the third-round threshold. [Post-bonus](postBonus.json) fetched $F012 and reached mode 10. [Failure](failure.json) fetched $EF52, $EF2B, $EF56, $EF63, $9B4C and $EF75, ending at phase 6. [Acknowledge](acknowledge.json) fetched $EF93 and reached mode 10. These artificial runs confirm separate continuations and an executed sibling phase advance. None of the four gap starts was fetched in these windows. Earlier park misses were superseded by passage and fire. All five events and the competition terminal return have prior evidence. No additional distinct boss or credits milestone identified.
