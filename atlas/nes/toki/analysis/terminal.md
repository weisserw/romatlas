# Toki — terminal incomplete at pass-002

ROM classification: 100.00% (393231 / 393232 bytes classified; 1 bytes unknown).

The display rounds up. 62,209 code bytes and 331,022 non-code bytes have structural evidence. The sole gap is physical [0xD5BC,0xD5BD), PRG 6 CPU $95AC in [6,7,14,15]. [Per-bank results](progress.md) and [investigation](investigation.md) separate static classification from the 7,365 distinct fetched starts, 3,592 natural. [Scenarios](scenarios.json) include normal first-stage play and two-player setup. RAM shortcuts reached later stages, bosses and the ending. No independent credits route was established.

## Coordinator decision

I checked the [first review](redirect/r1-tails/handoff.md) and [second review](redirect/r2-exits/handoff.md) against the physical bytes, [decoded paths](pass1/paths.tsv), [comparisons](redirect/r1-tails/check.txt) and [current source](../commentary/reading-after.asm#L10712). The branch at $9581 bypasses the candidate to $95AD. The shorter timer path returns at $95A2. Retirement sets $0300 and $030F and returns at $95AB. The bank 7 counterpart $B0BE–C6 has the same stores and no intervening byte before the hidden-bit check. This rules out a mandatory second exit in that layout. At physical $D63A the branch displacement is +8, targeting $9634. Only this branch position could need the extra byte to stay within backward branch range.

Four other double returns have independent branches to the second byte. The same pair occurs in data at physical $8687. Neither observation determines the role here. The first byte of this pair is already established code, leaving just one $60 with no distinctive state, stack or record constraint. The accepted [R1-hit-zero](pass2/handoff.md) had an independent complementary result contract as well as repeated placement. Entry was never required. A spare return and an isolated leftover byte still fit equally well here. Forced execution cannot resolve that distinction. Reopen for a supported separate exit convention or a specific reference or data access. No ready or unfinished method remains in the [lead history](leads.json).

## Acceptance

[Pass-002](pass-002-verification.json) and [current commentary](../commentary/handoff.md) rebuilt byte-identically. Store and portable map validation passed. Map, internal state and both frozen inputs share SHA256 b97fd44a5e0778b38792139b8895bbf3543ed90ec02fcbb96e8fb71c4920516a. [Editorial audit](../commentary/editorial-audit.md) and [audit report](../commentary/audit.json) cover the current source including the explained unknown. [NES-01](toolkit-issues.md) is one confirmed nonblocking controller input issue. Use the complete button list for replay. Historical evidence and generated files stay local. No archive, publication or cleanup performed.
