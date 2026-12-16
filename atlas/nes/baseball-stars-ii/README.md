# Baseball Stars II (NES)

Baseball Stars II is a baseball game released for the NES in North America in 1992. Custom teams earn money through league play, letting managers develop individual players over a season.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/baseball-stars-ii --rom "/path/to/game.nes" --out /tmp/baseball-stars-ii-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`7a2a1f6e394057b860b3fc1bb8b7df0652f3aae7a0017ec8503c7f35dd49290d`](7a2a1f6e394057b860b3fc1bb8b7df0652f3aae7a0017ec8503c7f35dd49290d/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
