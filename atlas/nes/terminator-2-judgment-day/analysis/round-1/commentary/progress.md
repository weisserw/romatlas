# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

### Pass 001, fixed banks

PRG 14 and 15, physical $1C010..$20010 including the unexplained three-byte gap, first review complete. Verified byte-identical with source digest 3a16f213dc260836b8b8f5bfb27196547818c7bacaebd6b9a5015d2035e7ba14. All other regions pending, including header and CHR. Shared RAM aliases, continuation names and cross-window calls still under review. Local editorial notes and the source-edit helper live in analysis/c1. No structural changes.

### Actor pair

PRG 0 and 1, physical $10..$4010 including the possible return, reviewed. Chase projection, actor states, child and script contracts covered. Digest 04406851390c60113cbbd98775bc0289e4faa02be0ab167baecf519ddb5bd503 verified byte-identical. PRG 2–13, header, CHR and cross-source symbol checks pending.

### Campaign, sprites and spawning

Reviewed header and PRG 2 through 7, physical $4010..$10010. Covered dual dispatch and script contracts, motion, clipping, spawning, tally conversion and edge cases. Digest d579b4a872d597517c87ca4712b87ffc164692b409e3cc4cf0aa396a636a6532 verified byte-identical. PRG 8 through 13 and CHR pending with shared symbol and reading checks.

### Remaining structural inventory

Reviewed audio streams and command variants, report and ending, payloads and CHR backing. Resolved a conflicting triangle timer symbol. Full source verified byte-identical with digest 2ced3b6ae378d5cd0333f41039713fd8dfcec82bfaf9b507616badacb868f8a1. Reading copy review, branch, RAM alias and constant refinements still pending across banks.

### Pass 001 handoff

All 536 review regions and 1765 local units reviewed across 262,160 bytes, with editorial acceptance pending. The two unclassified gaps are documented in [uncertainties](uncertainties.md). The map and ROM remain unchanged. No pending classified ranges or known readability backlog. The verified source contains all 18,343 primary instruction starts plus entry aliases and explanations for 40 overlapping starts. Direct control transfers and ordinary memory operands now use symbols. Numeric absolute CMP and BIT operands in overlapping paths intentionally preserve the dual interpretation.

The final reading pass checked the caller and consumer paths below. It corrected display termination, controller button order, reused spawn and story storage, clipped coordinates and packed table explanations. Bulk unrolled palette and attribute writes use one explanation for the entire sequence. Large raw assets retain their physical boundaries.

| Algorithm | Buildable game.asm lines | Reading copy lines |
|---|---|---|
| Signed lane projection with depth and half-step | 6967–7009 | 6969–7011 |
| Bounded ratio and zero divisor | 13957–13985 | 13959–13987 |
| Digit borrow and zero clamp | 14630–14645 | 14632–14647 |
| Pose directory and nine-way clipping | 14951–15053 | 14953–15055 |
| Signed part clipping before OAM commit | 15612–15681 | 15614–15683 |
| Spawn window, history and free slot | 16356–16477 | 16358–16479 |
| Pitch, envelope, effect priority and slide | 16859–17130 | 16861–17132 |
| Split command return planes | 18368–18400 | 18370–18402 |
| Inline display dispatch and parameter widths | 22061–22198 | 22063–22200 |
| Map edges through quadrant merge | 23570–23974 | 23572–23976 |
| Final report through split animation | 19952–20269 | 19954–20271 |

[Verification](verification.json) passed byte-identically after all edits, with source SHA-256 812781463cb06253b4f242f23477d0479df47bf6ec0ca1d931e670bb9cd8213d. [Reading copy](reading-after.asm) refreshed. Frozen input map and state digest 944330b90a7967ac83b52e2767df545a500a821fbd3d4d70ccc356aabdd33dfe. No final audit run. The pass-specific editing helpers in analysis/c1 describe this baseline only. Preserve the reviewed source and inventory across rounds.
