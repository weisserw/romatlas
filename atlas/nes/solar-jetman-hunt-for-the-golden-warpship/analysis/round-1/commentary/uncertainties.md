# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1, pass-001

- **C1-NMI** covers W1–7 at CPU $FFE9..$FFEB, the seven physical triplets beginning at $00FFF9, $017FF9, $01FFF9, $027FF9, $02FFF9, $037FF9 and $03FFF9. Compare [the main continuation](source/game.asm#L14299) with [the W4 copy](source/game.asm#L24870) and [W7](source/game.asm#L34760). A selects zero before every standard NMI continuation. The other windows contain $4C,$FF,$FF where the main window uses an indirect jump, immediately before a uniform run. Compare the landing and return addresses of the other replicated switch paths to decide if the boundaries constrain all three bytes independently of normal execution. Test the competing interpretation of one marker byte and two bytes of fill separately.
- **C1-RTS** covers physical $020066 in W4, CPU $8056. [LoadPopulation](source/game.asm#L23405) tail-calls [the common dispatcher](source/game.asm#L24838) with the terrain restore selector. Its RTS returns directly to the original caller. The next independent service begins [one byte later](source/game.asm#L23437). Trace low-byte service selectors, alternate continuations, split pointers and comparable early exit conventions before deciding whether the isolated $60 has its own return contract. Its opcode alone is weak evidence.

Wn uses effective PRG slots [4n, 4n+1, 4n+2, 4n+3]. These are commentary question IDs for redirect. The [pass record](../analysis/investigation.md) remains the structural reference.

Game-level names for some actor effects, transitions, stock and power-up variants remain uncertain. Slot columns and page-one buffers change role across scenes. Large art and sound blocks remain bounded by the source inventory. The table aliases name observed lookup bases or biased indices without claiming independent resource boundaries. In particular, W2:$83E1, W6:$892E and W7:$B46B have short non-code patterns but no confirmed direct consumer. The signed actor selector domain is still limited by the evidence in pass-001.
