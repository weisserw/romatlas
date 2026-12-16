# Back to the Future Part II & III (NES)

Back to the Future Part II & III is a puzzle platformer released for the NES in North America in 1990. Marty travels among three versions of Hill Valley, returning misplaced objects to their proper times.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/back-to-the-future-part-ii-iii --rom "/path/to/game.nes" --out /tmp/back-to-the-future-part-ii-iii-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`233f8edf9573f247f6a23f00ea79c277ee8eff7e050107210eaa52645086017d`](233f8edf9573f247f6a23f00ea79c277ee8eff7e050107210eaa52645086017d/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
