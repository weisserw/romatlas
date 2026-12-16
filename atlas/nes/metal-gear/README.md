# Metal Gear (NES)

Metal Gear is a stealth action game released for the NES in the United States in 1988. As Solid Snake infiltrates Outer Heaven, players can tune his radio to different frequencies to ask allies for advice.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/metal-gear --rom "/path/to/game.nes" --out /tmp/metal-gear-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`1abb14a68432056b40ff36471a8c067f4c89380c7c47efd2f54e7d8f70c68b62`](1abb14a68432056b40ff36471a8c067f4c89380c7c47efd2f54e7d8f70c68b62/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
