# Pass-003 review notes

The [strict audit](audit.json) passed on all 2,296 regions and 2,039 units. The final rebuild was byte-identical. The [pass-002 editorial findings](../analysis/round-2/commentary/editorial-audit.md) remain applicable to the source at the same line numbers, including sound priority, action lists, numeric BIT operands, frame and branch contracts. The previous unknown classification is superseded at three bytes. [C3 checks](progress.md) cover the new notes and their dependencies. [Uncertainties](uncertainties.md) retain the unresolved interpretation of each byte. No new label, entry point or format is inferred.

## Coordinator acceptance

Compared the refreshed [reading copy](reading-after.asm) with round two. All six changes are comments. Down skips the speed increment on a nonzero flip result, the erase dialog swaps style bytes on complementary branches, and the shared actor path clears the change flag. The other three edits explain the limits of the Manual classifications. No address-based suffixes or outstanding naming issues surfaced.

Followed FindActionSound from the actor and action triples through the ordered event pairs. The comments explain why a larger key ends the search and how event plus one distinguishes a hit with effect zero from a miss. Checked this against SoundEventLists and the separate possible list. CopyFarBytes explains the zero count wrap, the bank crossing at $C000 and restoration before the table. EnterStackFrame distinguishes the two saved returns, the signed local allocation and the synthetic exit. The fade calculation separates brightness indexing from exceptional hues. No further edits required.

The [audit](audit.json) refreshed the reading copy without changing its C3 digest. The three Manual Data bytes still lack structural proof.
