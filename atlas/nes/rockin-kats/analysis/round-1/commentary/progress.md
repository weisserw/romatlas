# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Round 1 from pass-001. Verified prepare, reviewed inventory, bank contracts and field references. Authored helper and routine notes in analysis/commentary1. Password boundary concern published in uncertainties.md. Assembly integration, review records, reading and fresh rebuild in progress.

## Round 1 handoff • pass-001

Current-source readability complete for this baseline. The local [source](source/game.asm), [reading copy](reading-after.asm), [review](review.json) and [verification](verification.json) are the maintained checkpoint. Frozen inputs match maps/current.json and analysis/state.json. Prior notes above describe preparation only.

- All 1,588 scaffold entries reviewed, including all 67,184 code bytes, 63,868 data bytes, 16 text bytes, 131,072 pattern bytes and the seven uncertain intervals. 990 named code units span routines, shared tails and dispatch handlers. There are 2,183 unit fragments and 4,417 labels. Code coverage of the inventory, in-range source links and unchanged image digest checked by analysis/commentary1/check_inventory.py. No classified-source ranges deferred.
- Examples include FilterSpawnByProgress and its stack bypass, ApplyShotMotion and fractional motion, tiered LookupLifePrice, EnterSelectedChannel, boss phases, the controller edge detector, NMI queue formats, the 190 inline calls and the layered sprite and audio interpreters. Hardware, RAM, slot fields and queue flags have symbols. Short arithmetic literals, unproved constants and two bank-dependent accesses retain numbers. Exact meanings of game-specific fields and generic record layouts are tentative. See [uncertainties](uncertainties.md).
- The preparation and integrated source batches rebuilt byte-identically. Final commentary.py verify reported byte_identical true with ROM SHA-256 0e486a994e97c6a58a54ed8ee5128353d3906761aa6eaa78ca897e506d8d7bd6 and source SHA-256 bedc72ab16ce86c4a93bc57c4bb1f34f06f5d28b3de3abca71398c4c1d1ba001. commentary.py read refreshed reading-after.asm after verification. Local helpers under analysis/commentary1 are historical authoring records tied to pass-001. Do not rerun them over later commentary. Draft outlines and previews are superseded by the maintained source.
- ROM classification: 99.99% (262140 / 262160 bytes classified; 20 bytes unknown). Half-open file gaps in hex are [00010,00012), [007B4,007B5), [058D1,058D2), [083AD,083AF), [1C959,1C95F), [1EA9E,1EAA5), [1FB4B,1FB4C). Editorial audit remains pending for final acceptance.

Redirect should start with the R1 password glyph boundary at physical $0A125, the alternate CHR selector and R1-residual. Check the projectile curve bias separately. See uncertainties.md for bounded recipes. No map, toolkit, input or baseline edits.
