# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

* The inventory flags settle one earlier ambiguity. CollectJewel, CollectRing and CollectRuby at [lines 2010](source/game.asm#L2010), [2159](source/game.asm#L2159) and [2034](source/game.asm#L2034) set $60, $61 and $62 and select acquisition numbers eight, nine and ten. Seven-tile names start at $9861. The same ten entries feed [ShowInventory](source/game.asm#L5683). [Varalys placement](source/game.asm#L10944) and [room music](source/game.asm#L14079) use that treasure trio. The three [fairies](source/game.asm#L3140) use $64–66, whose combined $67 flag is checked alongside the grave flag for [Dragon damage](source/game.asm#L2515). The [redirect review](../analysis/redirect/r01-7816845fff92/findings.md) corrected the earlier interpretation. The slot evidence agrees with the static check, but the retained samples omit the placement instructions.
* [MusicChannels](source/game.asm#L14630) gives explicit stream bounds. Both stream readers use two-byte records. The bonus and field tracks reuse pointers. Three [pulse wrappers](source/game.asm#L14583) select the same presets as the death scene, which calls the general routine directly. Natural invocation of those wrappers is unconfirmed.
* Field and portrait readers establish the origin and stride for each sprite pattern. Offsets in [EelPattern](source/game.asm#L12573) after the four direction pairs and [SmallPattern](source/game.asm#L12582) beyond the first two pairs look like additional patterns. Nearby draw paths do not establish a more specific use.
* The two counter-dependent password branches compare strings before ordinary entry processing. Their conditions and effects are documented statically. No special entry, unassisted quest completion, exact author intent or execution of every handler is claimed.
