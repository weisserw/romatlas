# Round 2 commentary

Complete for pass-002. The previous tree is preserved at analysis/round-1/commentary. Verified that baseline assembly changes exactly match three physical replacements, with unchanged assets and unchanged scaffold identities and evidence elsewhere. Carried prior naming and explanations by physical range. Checked contiguous coverage, source references, comments above all 949 units, named memory and transfer operands, and the surrounding control flow. All 242 entries reviewed. No classified work deferred.

RoofTerminalReturn at $D0DF and RangeHudTerminalReturn at $15E2B explain the bypassed returns. RestartViaResetVector at $1DF1A–$1DF1F distinguishes a serial reset from ordinary PRG writes and refers directly to Vectors+2. See uncertainties.md for the sound byte and inherited limits. Classification remains 262159/262160.

Fresh commentary verify passed byte-identically against input SHA-256 823e1cecdeb1255d939873958c430fef155dfa2fd8869aed44d89e02a8c8ab48. Refreshed reading-after.asm SHA-256 12a8e6c7dc6b2aeaf277b6ac6211e5d5d6bb62140461a672961c6c9f8ecf4912. No toolkit issues found. Final editorial audit pending.

## Final editorial acceptance

The [editorial review](editorial-audit.md) and [audit](audit.json) passed for all 242 entries and 949 units. The audit rebuilt the current assembly byte-identically and refreshed reading-after.asm. The single explained unknown remains.
