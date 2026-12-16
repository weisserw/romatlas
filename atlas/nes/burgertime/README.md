# BurgerTime (NES)

BurgerTime is an arcade platformer released for the NES in North America in 1987. Peter Pepper walks across giant ingredients to drop them onto plates while dodging hot dogs, eggs and pickles.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/burgertime --rom "/path/to/game.nes" --out /tmp/burgertime-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`5c5295ed80c487f36b84947f41834e4e5115745976ae365d9f3eed0aee7146d0`](5c5295ed80c487f36b84947f41834e4e5115745976ae365d9f3eed0aee7146d0/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
