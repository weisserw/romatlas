# All-Pro Basketball (NES)

All-Pro Basketball is a basketball simulation released for the NES in North America in 1989. Five-on-five matches use a scrolling view that flips orientation as play moves between halves of the court.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/all-pro-basketball --rom "/path/to/game.nes" --out /tmp/all-pro-basketball-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`2f5e8a14121248755b5578119fdb1ef6f893f2bdbef955e8d401480b079cfebc`](2f5e8a14121248755b5578119fdb1ef6f893f2bdbef955e8d401480b079cfebc/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
