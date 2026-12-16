# Double Dare (NES)

Double Dare is a game show adaptation released for the NES in North America in 1990. Teams answer trivia questions, take physical challenges and race through an obstacle course based on the Nickelodeon show.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/double-dare --rom "/path/to/game.nes" --out /tmp/double-dare-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`8db66842bc72b741d2d5052d2bade370859e3fe5ee7c37ba2e17e5cbd98ad26f`](8db66842bc72b741d2d5052d2bade370859e3fe5ee7c37ba2e17e5cbd98ad26f/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
