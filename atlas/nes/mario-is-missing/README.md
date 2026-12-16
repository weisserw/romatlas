# Mario Is Missing! (NES)

Mario Is Missing! is an educational adventure released for the NES in the United States in 1993. Luigi uses clues to identify cities around the world and answers geography questions to return stolen artifacts to their landmarks.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/mario-is-missing --rom "/path/to/game.nes" --out /tmp/mario-is-missing-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`0c467bbf0742f2a36da0c9d0857be7a8c0de8624511c335b0352266a5b39857f`](0c467bbf0742f2a36da0c9d0857be7a8c0de8624511c335b0352266a5b39857f/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
