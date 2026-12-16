# Round 3 · pass 003

The [round two tree](../analysis/round-2/commentary/) is preserved. Both frozen inputs match the current map and state. The only generated change divides $7D2F–30. The [carry check](../analysis/comment3/carry.py) compared physical boundaries, metadata and image identity, retained unaffected reviews and updated the dispatch table, trap, continuation and skipped byte. [Final checks](../analysis/comment3/finish.py) reconciled labels and line links and checked contiguous unit coverage. These scripts document this transition only.

Before final cleanup, 1,335 regions and 3,205 units were reviewed, including the five unknown bytes. No classified range deferred. The review covered the header, all PRG and CHR banks and their source references. Changes include the room 61 palette read and replacement, PRG 2 contact hook addresses, reversed pose and position callbacks, turn priority branches, movement checks, room setup units and the single zero before Reset. [Uncertainties](uncertainties.md) remain. [Verification](verification.json) matched every byte and [the reading copy](reading-after.asm) was refreshed.

## Final editorial acceptance

The [final review](../analysis/editorial/review.py) checked the complete physical inventory, unit links, direction tables, zero words, numeric address operands and bank-sensitive pose references. Corrected the PRG 0 pose alias at 2:B58B, named the data-window pointer separately and clarified timer expiry and phase underflow. Split the 27-byte pose lookup into three nine-byte units. Updated the boundary notes from [redirect 3](../analysis/redirect/r3/handoff.md).

The [audit](audit.json) passed for all 1,335 regions and 3,207 units in [review.json](review.json). The fresh [verification](verification.json) matched the ROM byte for byte. The refreshed [reading copy](reading-after.asm) contains the verified source. No classified source deferred. The five unknown bytes remain unresolved.
