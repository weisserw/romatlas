# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 — current-source review complete

Input pass-001. Frozen map and state match the live files. Reviewed all 1,188 physical entries including both single-byte unknowns. The 18,940 code bytes span PRG pages 0, 2, 5, 14 and 15. All 243,218 non-code bytes include header, tables, inline arguments, bulk graphics and sound, padding and vectors. No deferred readability ranges. The final editorial audit remains pending.

The source and inventory identify 556 routine or internal entry points, 648 additional control targets and 85 named structures. Units crossing scaffold boundaries have records for the intersecting pieces. Scene-specific aliases separate reused RAM, including password cursor, instrument return and interior movement. Inline task words, handler tables and vectors use their effective execution windows. See [uncertainties](uncertainties.md). The local analysis/c1 files document one-time editing steps. Do not replay them over maintained source.

Initial and refined builds matched. The final [verification](verification.json) after resolving the shared title and flight CPU address and naming the dispatch words matched all 262,160 bytes. [Reading copy](reading-after.asm) refreshed. Source digest b3e4749235b929a0194b72544bfe76a9874ec3ed3fece71afcf7000dc6cbe555.

## Final editorial acceptance — pass-001

Incorporated [redirect evidence](../analysis/redirect/r1/review.md) while preserving the cited source line numbers. Added call-sign and shared engine tail records, corrected radio and flight comments and checked routine summary consistency. [Editorial review](editorial-audit.md) and [toolkit audit](audit.json) passed for 1,188 regions and 1,173 unit records. The fresh rebuild matched all 262,160 bytes and refreshed [reading-after.asm](reading-after.asm). Final source SHA-256 is 2ae1eb40034463ce483abed4b46ae521157828fa0f671b0568db0ec78ac144ba. No outstanding editorial ranges. Both NES-01 fragments remain structurally unknown.
