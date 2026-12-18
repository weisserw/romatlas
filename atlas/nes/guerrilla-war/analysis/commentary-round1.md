# Commentary handoff for round 1

ROM classification: 99.99% (262125 / 262160 bytes classified; 35 bytes unknown).

Input and output checkpoint pass-001, unchanged maps. Current-source readability is complete across the 657 entries. [Progress](../commentary/progress.md), [review](../commentary/review.json), [source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm) and fresh [byte-identical verification](../commentary/verification.json) are local. Final editorial acceptance is pending. No lead IDs consumed or issued. No toolkit issues found. See [report](toolkit-issues.md).

Redirect should check the fixed-bank CreditOverflowExit jump at FD7A to bank 10 CPU 8D44, physical 14D54. ReadCreditRecord adds an eight-byte stride to a directory word. The exceptional exit has a return stack even if ordinary selectors never overflow. Check entry contracts separately from normal reachability. The remaining isolated returns, attribute gaps and aligned slot tails are listed in [uncertainties](../commentary/uncertainties.md) and the prior [physical inventory](investigation.md).

For progression, start with the page selector in AreaSettings, then ReadSpawnRow in pair 6/7. The nonzero relative offset is added to its indexed byte. Event triples end when the first byte has bit 7, and the third byte's high bit requires both players. Types below six are scene controls. For other types use pair 4/5 SpawnDescriptors to get slot class, last slot, state and script. LoadSlotState uses pair 6/7 and three sparse masks. Compare the resulting SlotState, SlotScript and SlotCursor against TickObjects and TickObjectScript to identify a representative late encounter. No boss identity was confirmed by commentary.
