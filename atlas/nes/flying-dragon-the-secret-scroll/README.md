# Flying Dragon: The Secret Scroll (NES)

Flying Dragon: The Secret Scroll is a martial arts game released for the NES in North America in 1989. Side-scrolling journeys alternate with tournament bouts where markers indicate openings in an opponent’s defenses.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/flying-dragon-the-secret-scroll --rom "/path/to/game.nes" --out /tmp/flying-dragon-the-secret-scroll-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`3ff7f1d20d8e13c6d10b757c5b8d3edffb87d907e5ff0591b0806fd1d0f1c1c2`](3ff7f1d20d8e13c6d10b757c5b8d3edffb87d907e5ff0591b0806fd1d0f1c1c2/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
