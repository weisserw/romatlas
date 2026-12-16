# Commentary progress

## Round 2 · pass-002

Preserved the [complete pass-001 tree](../analysis/round-1/commentary/) before preparation. The new frozen map and state match the live files and pass-002, SHA256 d9fa958a17bc523b97923a12ac4e552932ee5afca8bf3139ae1cdfa43a824b0f. The generated assembly diff only replaces the two nine-byte spans at physical $0CDD3 and $1CDD3. [Carry checks](../analysis/r2/carry.py) compared every prior boundary, unchanged identity, view and evidence record, plus the backing image and layout. The helper requires a pristine pass-002 source.

The [inventory](review.json) covers [0,262160) with 1,026 reviewed records and 1,370 reviewed units. These include 750 code spans, 118 data, 92 text, 46 padding, 16 CHR and four explained gaps. Checked partition, unit extents and source anchors. No classified sections deferred. Final editorial review remains pending.

[Source](source/game.asm) now ties both DebugMaskFragment copies to the editor’s inactive value and the DmcPairs base constructed by PlaySample. The new code has no known entry and both paths lead to data. Updated the preset, debug call contracts, pitch scratch alias, caption pointers and bit isolation labels in both engines. Revised the two double-return notes. [Remaining questions](uncertainties.md) cover the six ambiguous bytes and unresolved meanings. No new runtime claims, structural edits or lead IDs.

[Verification](verification.json) rebuilt 262,160 bytes exactly, ROM SHA256 2675fa20e79a6ab27fcce4bb50757a133af88563ac426f18b1089b63ba859631, game.asm SHA256 e32b704deeb4b3a4d14056906d63b7ad71b73cb5473d0e4ecca5b17d2cdc9fe7. Refreshed the [reading copy](reading-after.asm). Start and handoff had 24 GiB free and 188 KiB scratch. No toolkit issues found ([report](../analysis/toolkit-issues.md)).

## Final editorial acceptance · pass-002

[Editorial findings](editorial-audit.md) and [audit](audit.json) supersede the pending status above. All 1,026 records and 1,370 units passed. Both engines now identify the sound dispatch and shift endpoints, use controller aliases in the editor and document cursor wrap and nominal DMC lengths. Final game.asm SHA256 48951af409385f2ee6f13ff14474427c1a059e094fd2628e607f5b94a2a5ab20. The audit verified the full ROM byte for byte and refreshed the reading copy, checked against the final source. Six bytes remain structurally unknown. No toolkit issues found. Free space 24 GiB, scratch 188 KiB.
