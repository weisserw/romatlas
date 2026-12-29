# Pass-004 editorial acceptance

The [inventory check](check.py) matched both frozen inputs to the current map and state. The reviews still cover all 262,160 bytes. Reused prior work on the unchanged scaffold and checked source locations, physical ranges, unit definitions and bank contexts. Reviewed the [trailing return evidence](../analysis/r4/review.md), the [final transfer analysis](../analysis/redirect/r4a/handoff.md) and their affected source. The seven inferred returns still have no established callers.

* Checked symbol definitions and numeric control transfers across [game.asm](source/game.asm). Examined long numeric endings against their operands. Replaced two event pointer low-byte suffixes with SelectEventList and named the actor setup, vertical tests and tile override paths for what they do. Room, trigger and phase numbers distinguish dispatch entries.
* Followed the street scatter path through allocation to the reads at lines 17931–17936. Three comments had treated the shared scratch bytes as an event pointer. These consumers feed ActorTimer and SetActorHeading separately. Corrected the source and [inventory](review.json) while retaining the genuine event list use at line 11447. Checked that edited names and summaries propagated without moving source lines.
* Compared the CHR copy loop and its inclusive boundary at lines 35590–35671 with the eleven unknown notes. The final note at line 41929 explains the inferred frame sweep and the conflict between the copy destination and the jump targets. No execution claim follows. [Remaining questions](uncertainties.md) include trigger reachability, object identities and the physical representation of apparent RAM code.

No known editorial gaps remain. Classification is incomplete at 258,500 bytes. The eleven unresolved spans total 3,660 CHR bytes.

The toolkit [audit](audit.json) accepted 2,100 regions and 3,355 units, rebuilt the ROM byte for byte and refreshed [reading-after.asm](reading-after.asm). The refreshed listing includes the corrected scatter and CHR notes.
