# Dr. Jekyll and Mr. Hyde (NES)

Dr. Jekyll and Mr. Hyde is an action game released for the NES in North America in 1989. Stress transforms Dr. Jekyll into Mr. Hyde, who must fight through a nightmare version of the same streets in the opposite direction.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/dr-jekyll-and-mr-hyde --rom "/path/to/game.nes" --out /tmp/dr-jekyll-and-mr-hyde-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`3e2872c000e97f052b3092e03be2071adca572173cbdc90f48dc9148f06f8450`](3e2872c000e97f052b3092e03be2071adca572173cbdc90f48dc9148f06f8450/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
