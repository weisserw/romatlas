# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

C1 pass-001b prepared byte-identical. Source still pending throughout. analysis/c1.py decodes source operands and analysis/c1notes contains draft routine coverage for PRG pairs 0 through 5. Next cover pairs 6 and 7, apply labels and notes, inspect and verify.

C1 first assembled pass verified byte-identical (game.asm SHA-256 6b5cf13b5c3bebf4d12bfa1d83aeda51ad47adfa935ee36b4292cbfe3fffad54). All source has names and commentary. Pending editorial work across all PRG pairs includes local branch phrasing, RAM aliases, inventory and fresh audit. Reapply with analysis/c1.py, c1notes and c1data.

## C1 completed on pass-001b

The maintained [assembly](source/game.asm) and refreshed [reading copy](reading-after.asm) cover the header, all 16 PRG banks, the vector tail and 32 CHR pages. All 14,373 instructions have been processed. The review contains 607 named routine or block starts with purpose notes and 340 data units, split at scaffold boundaries into 1,269 records. All 1,126 other local destinations have individual names. The 440 definitions include controller, camera, bank, sound, player, actor and object fields plus aliases for scene storage. The [inventory](review.json) retains the frozen regions and associates each split with its source and context.

Replaced the first pass's mechanical branch names throughout. Checked the two collision paths against their writes to health, added room and animation aliases and separated the script command handlers. Inline lists use handler names. Short tables expose their values. Mixed packed assets keep local binary references. [Uncertainties](uncertainties.md) include the static selector entry and the assisted encounter.

Fresh verify, read and [audit](../analysis/c1-audit.json) succeeded on source SHA-256 c455372e4176f20547bb1696ff76e9141733a20e373b093c09b442cd206137a0. The full rebuild matches the input. No pending editorial ranges. Preserve this maintained source for further edits. analysis/c1.py and its note tables are the first-round transformation record.

## C1 final acceptance after R1

Compared the frozen state and map with unchanged pass-001b. [R1](../analysis/redirect/r1/review.md) resolved the speed threshold, duration and bearing table extents, sprite packing, encounter sources and fight transfer aliases. [Applied](../analysis/c1final.py) 19 focused changes to the assembly comments and matching review summaries. Preserved all 19,528 source lines by position. Corrected the review locations for the extra blank lines at bank headings and checked every unit against its label. Earlier C1 notes and audit remain historical records.

[Final audit](../analysis/c1-final-audit.json) accepted 791 regions and 1,269 records, verified the exact ROM and refreshed [reading-after.asm](reading-after.asm). Source SHA-256 dfa457364a6de809f5e2320404ddca45d7ab03f2f273efafd4819ed21f4765cf. No pending editorial ranges. [Remaining interpretations](uncertainties.md) include static entries, sound stream subdivisions and the assisted display limitations.
