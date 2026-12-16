# Galaga: Demons of Death (NES)

Galaga: Demons of Death is a fixed shooter released for the NES in North America in 1988. Alien formations dive toward the player’s ship. Rescuing a captured fighter allows two ships to fly side by side.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/galaga-demons-of-death --rom "/path/to/game.nes" --out /tmp/galaga-demons-of-death-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`38f999bb2fa88893446d25a1885b0af1569f1260652d1c49332276c651315541`](38f999bb2fa88893446d25a1885b0af1569f1260652d1c49332276c651315541/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
