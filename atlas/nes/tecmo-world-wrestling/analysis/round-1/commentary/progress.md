# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 batch A
Prepared pass-001 and verified the initial build. Reviewed the header, match bank, pose storage banks, CHR and replicated reset/vector areas. Added paired actor fields, action arguments, replay layers, contact and dive physics, countdown, bot, display and bank contracts. The first build exposed relocatable data references at physical 1436. Explicit CPU view constants fixed the mismatch and verification passed byte-identical. Remaining physical half-open ranges [4010,7FF0), [10010,13FF0), [14010,17FF0), [18010,1BFF0), [1C010,1FFF0) hex, plus the final cross-bank symbol and reading check. Local edit helper uses notes and fields by mapper bank, resolves operands from the verified baseline and checks the working assembly digest before each patch.

## Round 1 batch B
Ring pair through opponent tail reviewed and verified byte-identical. New D1-Q2 reference recorded in uncertainties. Remaining PRG banks four through seven apart from trailers (physical [10010,13FF0), [14010,17FF0), [18010,1BFF0), [1C010,1FFF0)), then branch and operand cleanup, final reading, verify and handoff.

## Round 1 batch C
Menu pair including scene-specific RAM names, keyboard, training, score and continuation handling verified byte-identical after resolving two label collisions. Remaining banks 5–7 excluding trailers as above, then cross-bank and reading check.

## Round 1 batch D
Combat pair verified byte-identical including mirrored dispatch, contact and scoring paths. Remaining [18010,1BFF0), [1C010,1FFF0) and final cross-bank and reading review.

## Round 1 batches E and F
Announcer, contacts, credits, ending and sound covered. Resolved a conflicting transfer-count symbol and verified byte-identical. Reading refreshed. Remaining cross-bank symbol, branch and reading-copy repairs across the entire source before final verification.

## Round 1 current-source commentary handoff

Pass-001, 957 scaffold entries reviewed and 1,375 review units including cross-region fragments. Covered all 787 code regions (42,756 bytes), 147 data and 16 image regions, and explanatory notes for all seven unknown intervals (12 bytes). No classified ranges deferred. The editorial audit remains pending. See [uncertainties](uncertainties.md) and [D1](../analysis/investigation.md) for interpretation limits and the reverse-index finding for redirect.

Reviewed every mapped PRG pair, including low and high execution aliases and all reset copies. Named actor fields, scene overlays, bank selection, control flags, audio and graphics structures in [symbols.inc](source/symbols.inc). Added stage comments and branch names to [game.asm](source/game.asm). Converted 34 dispatch tables to symbolic word lists. The cross-bank review replaced opaque branch descriptions, tightened input, energy and fraction names, and separated aliases for temporary arithmetic. It also corrected a shared scratch-name collision caught in the rebuild. Local edit tables and helpers preserve the pass-001 physical annotation work. They depend on this exact baseline and working source digest. Do not apply them blindly after edits or remapping.

Checked these routes in [reading-after.asm](reading-after.asm) and repaired adjacent explanation gaps.

- Lines 930 and 27109 trace contact status from the actor offset through the banked movement handler. Lines 3807–3836 connect an action, its four-byte script step and the fixed handler words.
- Lines 5882, 6091 and 6314 follow the dive through directed distance, signed fixed-point velocity and the impact window. Lines 8356 and 8617 connect replay records to sprite output.
- Lines 10059 and 16844 contrast the ring and menu stream formats. Lines 19631 and 19794 show training input, timing and the meter.
- Lines 23067–23100 and 23347–23441 explain contact boxes, score bands and fractional energy updates.
- Lines 26664–26679 and 29508 show text expansion and caption packets. Lines 29886, 29973 and 30319–30454 follow the audio tick through channel selection, note parsing, octave scaling and command dispatch.
- Lines 13725–13758 document the reversed versus HUD reads for D1-Q2.

Final [verify](verification.json) succeeded with byte-identical ROM SHA-256 19381b0f5b368082d47cedddc10ba91987d2ce76a55b45112e899247d7213034. Reading copy refreshed and checked. Source hashes are in that verification record. Review coverage is distinct from classification and final editorial acceptance.
