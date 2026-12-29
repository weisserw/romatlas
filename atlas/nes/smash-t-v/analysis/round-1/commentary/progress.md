# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 handoff from pass-001b

Current-source readability complete across 36,677 code and 225,457 data bytes. All 854 scaffold entries have source locations, including explanatory notes on the eleven unresolved islands (26 bytes). The 1,241 unit records split routines at existing evidence boundaries. Entries use representative execution views and retain the original scaffold evidence. Editorial acceptance remains pending.

[Source](source/game.asm) and [reading copy](reading-after.asm) cover all nine executable banks, all other PRG data, iNES and CHR. The 673 commented code entries include shared tails, explicit empty responses and secondary paths. Hand-written branches distinguish transitions such as StopUpperParts and AimUpperVolley_EstimateFlight. Look up UpdateActorSlots for the two-bank behavior scan, TestDetailedPlayers for coverage masks and rectangle tests, and PlaySample for the wrapping DAC lookup. RAM aliases distinguish the reused tally, collision and playback workspace. The split dispatch columns now use handler references. [Uncertainties](uncertainties.md) lists redirect tests, including apparent award coordinates and result-screen pointers. No pending classified ranges. No additional gameplay or structural edits.

The first edit exposed a symbol collision and shared-handler ID alias. Distinct constants corrected the mismatch. A successful rebuild was followed by a branch and scratch-name pass and a fresh [byte-identical verification](verification.json) against the original. Reading copy refreshed after verification. Frozen map and state compare equal to current. No toolkit issues found. See [report](../analysis/toolkit-issues.md). Use the assembly and review records as authoritative. Earlier local annotation helpers and indexes are working notes tied to this baseline.
