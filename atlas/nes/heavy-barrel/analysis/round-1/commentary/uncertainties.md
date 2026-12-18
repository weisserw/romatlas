# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass-001 review

* [C1-motion-loop](../analysis/leads.json) concerns physical $1B495–$1B49D inclusive in bank 13, CPU $B485–$B48D. The first of the [three words](source/game.asm#L13507) selects the [disputed range](source/game.asm#L13708). The calls to [YieldLargeObject](source/game.asm#L14241) and ServiceStepMotion followed by a jump back match a complete coroutine. [ResumeLargeObject](source/game.asm#L14251) pushes the return address stored by the first call. The other motion paths have the same convention. Current classification as Data appears incorrect. The listing preserves this boundary for the structural pass. No natural execution of that selector is claimed.
* Object names describe the handler or operation. The same field can hold an ordinary motion count or a continuation, an item parameter or an origin. Slots, tile colors, type identities, some profile values and the exact game names of component variants remain uncertain. See [symbols](source/symbols.inc), [final encounter](source/game.asm#L9484) and [linked motion](source/game.asm#L13576).
* Map and sprite blocks are aggregate resources. Pointers, selected frame layouts and the decoder's visible parameters explain established uses without assigning every trailing byte a record or declaring it unused. For example, the distance index is byte-sized while its isolated run is shorter than 256 bytes. Natural selection of the last indices is unconfirmed. Pattern storage alone does not assign a visible scene to a tile.
* Code and data share CPU addresses across mappings. The named read bases represent operands in the stated window. The selected register and effective bank determine physical storage. Static handlers and tentative uses are separate from the progression evidence in [gameplay](../analysis/gameplay.md).
