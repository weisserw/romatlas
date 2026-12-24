# Round 2 commentary handoff

The verified pass-002 [baseline](baseline.json) matches maps/current.json and
analysis/state.json. Preserved the [entire prior commentary](../analysis/round-1/commentary/)
before preparation. Frozen assembly differences are confined to the card and
preset regions. Checked the new boundaries against [pass 002](../analysis/pass2.md)
and [redirect evidence](../analysis/redirect/r1-flow/handoff.md). Carried
unaffected reviews by physical range, kind, views and evidence. Recomputed
unit locations and checked ordering across the full partition.

All 289 [regions](review.json) and 819 units reviewed across 262,160 bytes,
including 14,799 instructions, header, data, vectors and CHR. No pending
readability ranges. Whole-ROM classification is recorded separately in pass 002.
No new reachability claims or structural questions. Final editorial audit pending.

* [Station search](source/game.asm#L7540) now branches past four positions
  and a mortgage mask. Named both rent overrides through their consumers.
* [Station audio](source/game.asm#L11516) identifies shared packed data.
  Both decoder modes increment before reading. Release and auction clips
  end at their nominal boundaries and leave the last byte unread.
* [Preset lists](source/game.asm#L14245) separate tile text from framing.
  Nine symbolic pointers cross selections 5 and 6. Documented 28 deed
  states, stock selection, starting squares and five-digit balances.
  An intermediate rebuild caught a digit misplaced in the 300 balance.
  Corrected it against the input before successful verification.

[Final verification](verification.json) rebuilt byte-identically with input
SHA-256 0c08c12f0c7f88f02ec6dfcdb2057ba6e43acd05870073d866c2a7f0761bdc71.
Refreshed [reading copy](reading-after.asm). See [interpretation limits](uncertainties.md).

## Final acceptance

[Editorial review](editorial-audit.md) resolved r2-contracts, named split
pointers and checked the carried inventory. [Audit](audit.json) passed on
all 289 regions and 819 units. Fresh verification byte-identical and
reading copy refreshed for game.asm SHA-256
7badb9e4da18825109b48c67922bb29395ded24a88478112da5a5fc22c96493f.
