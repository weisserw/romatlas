# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1, first edit checkpoint

Prepared from pass-001. Reviewed screen and cast scripts (0), audio (3), fixed services (14–15), header and pattern pages. Source names and stage notes maintained in [local editing records](../analysis/notes1/), with a source digest guard. [Verified byte-identical](../analysis/notes1/first-verification.json). Continue commentary on physical PRG banks 1–2, 4–13, including the two unknown gaps in 6. Recheck shared aliases, constants, derived branches and reading copy across all banks before handoff. No incoming or outgoing leads.
Second checkpoint includes PRG 1–2, 4, 12–13. Player controls, collision, camera, projectile logic, pickups and stage devices traced including shared return unwinds. [Byte-identical](../analysis/notes1/second-verification.json). Remaining PRG 5–11, shared references and reading checks.
Third checkpoint covers PRG 5–8, including suffix copies, actor pool, contact/shot logic and both residuals. A trial reference crossing PRG 8/9 failed verification at physical 74086. Constraining data aliases to their own physical bank repaired it. [Byte-identical](../analysis/notes1/third-verification.json). Remaining PRG 9–11 and all-bank alias, constants and reading checks.

## Round 1, current source reviewed

Completed PRG 9–11 encounter logic, both incremental line routines, shared scratch aliases, constants, branch targets and dispatch words. The charge-projectile probe and sprite fields now have separate aliases despite sharing storage. An intermediate build exposed a reused symbol for audio and the stage-four attack counter at physical 25154. Those symbols were separated and the editing check now detects such collisions. Later rebuilds succeeded.

All 1,843 scaffold entries reviewed across 393,232 physical bytes, including explanatory notes on both unresolved gaps. This covers 1,361 code regions and 28,117 instructions, 217 data, seven text and 256 image regions, and two unknowns. 1,661 distinct named inventory units with checked source links. No remaining current-source backlog. Final editorial acceptance stays pending. The pass-001 map and analysis store match the frozen copies. No new toolkit issue or lead ID. See [open meanings and redirect questions](uncertainties.md).

[Final verification](verification.json) rebuilt the complete image byte-identically with source SHA256 33628c7a24ecb9f5993b0755d890697ff9d60ea6b1ca767525ac111552dadba6. The [refreshed reading copy](reading-after.asm) was checked for gaps in multistage routines. Representative paths in the source and reading copy share line numbers.

- Lines 4292 and 4927 connect the three-byte music event, descending command index and symbolic handler table.
- Lines 7917–8066 trace alternating actor passes, slot eligibility and all 35 type handlers. Lines 8531–8773 show the hit path up to the first unresolved gap.
- Lines 23587–23820 show how the line walk initializes signed steps, chooses the major axis, carries error across calls and terminates. The final encounter uses the corresponding routine at 27695.
- Lines 27494–27670 show particle seeding, age-based fractional movement, boundary reversals and expiry. Lines 32265–32347 separate shot terrain offsets from directional sprite records and explain the optional third tile.
- Lines 39034–39083 show page-dependent collision nibble replacement and tile address arithmetic. Lines 40359–40400 install the frame and split vectors and consume gameplay results.

Follow-up reading check clarified which direction bits select four-byte records in FirePair, StepPairedShot, StepChargedShot and StepLargeShot. The three lookups at lines 32265–32347 now have separate lead-in notes. Refreshed all source links and the reading copy after [the earlier verified edit](../analysis/notes1/pre-wording-verification.json). The current digest and verification above reflect this change.
