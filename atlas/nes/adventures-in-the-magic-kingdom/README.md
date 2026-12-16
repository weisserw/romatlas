# Adventures in the Magic Kingdom (NES)

Adventures in the Magic Kingdom is a theme park adventure released for the NES in North America in 1990. A search for six silver keys takes players through attractions including the Haunted Mansion and Pirates of the Caribbean.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/adventures-in-the-magic-kingdom --rom "/path/to/game.nes" --out /tmp/adventures-in-the-magic-kingdom-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`3fe82532e09222c5010c34ff310a6e8b005e5f280a889a9587d28be1539de87f`](3fe82532e09222c5010c34ff310a6e8b005e5f280a889a9587d28be1539de87f/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
