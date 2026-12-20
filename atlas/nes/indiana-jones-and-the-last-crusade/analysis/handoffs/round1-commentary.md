# Round 1 commentary handoff

Current-source readability reviewed across all 68,916 code bytes and 193,201 non-code bytes, including the header. The 43 unknown bytes across 16 ranges have local notes. No classified-source range deferred. Reviewed the complete inventory via an instruction/operand index, routine-family and consumer analysis, directed inspection and listing checks. No independent second line-by-line human proof of every provisional field interpretation is implied. 2,402 regions and 3,052 units in [review](../../commentary/review.json). [Source](../../commentary/source/game.asm), [operands](../../commentary/source/operands.inc), [verification](../../commentary/verified-round1.json) and [refreshed copy](../../commentary/reading-after.asm). Editorial acceptance pending. No toolkit issues found.

Source examples by line in game.asm

* 11110 and 11250 explain selector carry polarity, stacked returns and four-byte frame records. Eight hundred thirty supported low/high immediate operands now name pointer destinations across the listing.
* 25979 shows the castle’s 21 split-plane addresses. The dispatcher subtracts one before RTS. The six audio tables already contain biased words, as seen at 39019.
* 41801 resolves a scene in two stages. 44342 separates the packed reader’s predicted symbols and literal bytes.
* 46993 documents the executed delay suffix. Retain the intervening unknown prefix until the entry question is settled.

Redirect should start with [R1-frame-hook](../leads.json), physical E1C0. The installs at lines 15300–15320 are overwritten. Compare the no-op hook at 12561 and frame callback at 11315 before deciding whether this establishes a disabled callback. See [remaining questions](../../commentary/uncertainties-r1.md), [uncertainties](../../commentary/uncertainties.md), [coverage](../coverage1.txt) and [toolkit report](../toolkit-issues.md). No map changes. Use the frozen baseline for later dependency checks.
