# Round 2 · current-source review complete

Input pass-002. The changed map and state required a fresh baseline. Preserved [round 1](../analysis/round-1/commentary/) in full. [Comparison and transfer](../analysis/commentary2.py) checked the generated listing delta and prior region contracts, then verified physical coverage, descriptions and label locations for all 170 entries and 471 units. No reading gaps deferred. Editorial acceptance remains pending.

[Source](source/game.asm) lines 2187 and 7230 now use RoundAdvanceTail and SoundTriggerTail. Checked the existing bonus expiry branch and voice five dispatch against their targets and return paths. The duplicate jumps have no known caller. Revised the two [unknown byte explanations](uncertainties.md) at lines 732 and 2507. [Fresh verification](../analysis/commentary2-verification.json) rebuilt all 65,552 bytes identically. Refreshed [reading copy](reading-after.asm).

## Final editorial acceptance

[Findings](editorial-audit.md) supersede the pending status above. Corrected the climb stack explanation and cell address byte order. Source line references remain stable. [Audit](audit.json) passed with byte-identical verification and refreshed reading copy. The historical transfer script predates these changes and would overwrite them.
