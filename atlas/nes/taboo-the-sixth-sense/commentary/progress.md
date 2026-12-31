# Commentary progress

## Round 2 · pass-002 complete

Preserved the [entire prior phase](../analysis/round-1/commentary/progress.md).
Prepared from the matching current map and internal state. The [review](review.json)
covers all 65,552 bytes in 303 regions and 347 fragments of 214 named units.
All 11,916 code bytes and 53,636 other bytes are reviewed. No deferred ranges.

Examples in [source/game.asm](source/game.asm) follow. Add two lines for
the header in the refreshed [reading copy](reading-after.asm).

- AssembleTitle at 1911–1943 reuses the staging area between panels.
  DrawFormPanel at 4329–4375 brings the two color paths to PPU $23DB.
- ReadArtSprite at 8156–8224 handles the terminator, clipping stride and
  optional fields. DrawRankBadge at 8283–8363 shifts the first digit for ten
  and translates nonblank tile codes into OAM entries.
- RestartReading through EmitDecodedSymbol at 8593–8666 restore the bit
  cursor, align a three-byte window and walk to a leaf.
- UnresolvedAfterDigit and UnresolvedAfterArt at 5709 and 8275 retain
  positional names. Manual Data by exception leaves both roles and code
  versus data unresolved. See [limitations](uncertainties.md).

[Editorial review](editorial-audit.md) complete. The [strict audit](audit.json)
passed with a fresh [byte-identical rebuild](verification.json) and reading
copy refresh. No toolkit issues found.
