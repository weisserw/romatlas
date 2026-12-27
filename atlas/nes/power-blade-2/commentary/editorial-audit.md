# Pass-003 editorial review

The [pass-002 review](../analysis/round-2/commentary/editorial-audit.md) remains applicable outside the two changed neighborhoods. Comparing the two listings and review inventories isolated four changed records. The other 2,228 retain their source locations, physical bounds and explanations. The previous gap entries now have individual Data units. The [coverage check](../analysis/checkreview2.py) found 2,232 reviewed regions and 4,180 contiguous unit segments over all 262,160 bytes. Its symbol scan found no address suffixes. No stale references to the replaced branch or routine names remain.

* [SpawnAboveByFacing](source/game.asm#L22639) tests facing bit 6 via carry. The positive and negative X offsets share a signed Y offset of −23. Both paths transfer to the same spawn helper. The [next byte](source/game.asm#L22659) lies outside that control flow.
* [Player update](source/game.asm#L34524) saves the old bank pair and jumps into the selected pair. The play-step table directs case 4 to the return at $EFE0. Its target skips the [preceding byte](source/game.asm#L34530).

Each isolated $60 is emitted separately with an explicit note about the user-authorized Manual Data exception. An RTS and non-code remain plausible at both locations. See [uncertainties](uncertainties.md) for the limits of interpretation. No classified ranges remain pending.

The [strict audit](audit.json) passed with a fresh byte-identical rebuild and refreshed [reading copy](reading-after.asm). The audited game.asm SHA-256 is 96bbbdaf2756c8f49ddd30d2968e7420e611d7062ca2074d02251f38b528d460.
