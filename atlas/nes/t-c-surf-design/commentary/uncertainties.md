# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round one

- Contact, actor and motion names describe the code paths. The depicted identity of each hazard, special pose and score label remains open. Compare the masks and probe tests in [source](source/game.asm#L3849) with the existing [scenarios](../analysis/scenarios.json) before claiming a natural route. Static alternate entries remain distinct from observed play.
- The extra expansion writes during audio initialization have no demonstrated effect on this cartridge. All 35 track pointers, including aliases, lead to lists using slots zero through seven. Slot eight would set priority bit four and overlap fields used by other voices. Its branch has no producer in those lists and the output loop selects only four hardware channels. This leaves open other possible callers. Envelope and stream boundaries within the larger data group need no finer classification here.
- The 44 uniform bytes at physical $7FDE..$8009 lie beyond all five ROM spans used by the nine round commands. They remain generic data because another reader or a fill purpose is unconfirmed. The CHR jump table maps logical selectors to banks 1, 2, 3 and 0 respectively.
- Scratch names describe context-dependent uses. Two cleared event bytes named RoundScratch and WaveScratch have no established later consumer. The message award path copies five digits but the addition consumes a sixth RAM byte. Its usual zero follows reset initialization.

The [redirect checks](../analysis/redirect/r1-fixed-prg/handoff.md) distinguish ten entries with no identified incoming edge from the [companion initializer](source/game.asm#L6961), called directly by spawn types two through five. The [alternate stack path](source/game.asm#L125) uses the caller’s X to store SP, and its temporary state three is overwritten before any state store. No sleeping or ordinary invocation is implied.
