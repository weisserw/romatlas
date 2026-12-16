# Color a Dinosaur (NES)

Color a Dinosaur is a digital coloring book released for the NES in North America in 1993. Players choose a dinosaur drawing and fill individual regions with colors or repeating patterns.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/color-a-dinosaur --rom "/path/to/game.nes" --out /tmp/color-a-dinosaur-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`9ad49d6d2d4f100ee1f2118822a78bcea65b103f32f3485a89dcd05f84242540`](9ad49d6d2d4f100ee1f2118822a78bcea65b103f32f3485a89dcd05f84242540/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
