# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

- File [15087,15088), CPU $BADF in fixed PRG1. See source/game.asm lines 9934–9960. ColumnPhase is cleared at $99F1, set to one at $B9E6, incremented after each half at $BB38 and cleared at $BBB2. Zero skips the dispatcher and even the table's zero word points elsewhere. The four-word table cannot extend through this byte without overlapping the next handler. This rules out a normal fifth handler word. It does not choose between an unused return stub and unrelated residue. Redirect can compare other embedded dispatch tables for similarly isolated exits and check alternate or computed entries. No map edit proposed.
- Area geometry and placement names describe shared pointers and consumers. Ten descriptors share six geometry sets. A fourteenth-byte copy boundary does not imply all surrounding words are used by the loader. Door search stops at the first aligned double FF key after 124 records. Similar fragments beyond it are not assumed reachable.
- Enemy species, exact upgrade identities, individual graphic subjects and tune names are uncertain. Names describe behavior, slot ownership, masks and observed changes. Tile and sound records were checked against indexed readers, pointer directories and repeated layouts. No claim that every graphic, note or repeated suffix is used.
- RemoveLinkedPiece compares A after incrementing X. The apparent bound is unusual. The original behavior is retained. Alternate starts inside BIT encode register loads or arithmetic on a separate path and need not correspond to naturally observed execution.

### After redirect

[Redirect review](../analysis/redirect/r1-column/review.md) compared all 19 inline dispatch layouts and inspected computed transfers. A crossing fetched the second-half entry under a controlled edit. The isolated byte still lacks independent evidence for either role. In area nine under an edited origin, command $66 yielded a blue winged figure with linked slots and $68 shots. This supports the linkage and firing interpretation. Species, defeat behavior during play and a natural route remain open. The removal loop compares A after incrementing X, so clearing a matching piece leaves zero for the next comparison. The drawing loop compares its slot index directly.

## Round 2

The [manual exception](../analysis/fallback.md) changes the inventory category at file 15087 only. The redirect rejection still applies. Use the four dispatch words and keep the following byte separate.
