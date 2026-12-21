# Pass 006 commentary

Preserved [pass 005](../analysis/round-6/commentary/) before preparing the changed map and state. The [comparison](check6.py) confirms unchanged evidence and views for 6,223 regions. Only five single-byte data notes changed in the generated baseline. [Source](source/game.asm) and [review](review.json) identify those five Manual fallbacks and explain the [uncertainties](uncertainties.md). No new execution or semantic claims.

Final editorial review covered 3,623 code regions (120,771 bytes) and 2,605 data regions (665,677 bytes), with 7,526 reviewed units. Reused existing reviews and checked all source links and code unit names. Inspected both script exits, both scene uploads and the loop boundary. In bank 36, ReverseDirectionForBounce is shared with BrakeTowardGround. KeepDirectionForAlternateBounce switches scripts without turning. These branch names replace ambiguous slot reads. No deferred ranges.

[Verification](verification.json) and the [strict audit](audit.json) both rebuilt the ROM byte-identically, SHA256 b0d74f4270ad5855f10224c460956f6dfe41d6673a38262ad0d37aa9ce103dd5. The audit passed and refreshed the [reading copy](reading-after.asm). Checked all five notes and both bounce branches in that copy.
