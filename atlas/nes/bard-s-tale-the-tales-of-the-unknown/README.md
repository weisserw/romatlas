# The Bard's Tale: Tales of the Unknown (NES)

The Bard's Tale: Tales of the Unknown is a fantasy role-playing game released for the NES in North America in 1991. A party explores the streets and dungeons of Skara Brae in first person, using magic and bard songs to survive.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/bard-s-tale-the-tales-of-the-unknown --rom "/path/to/game.nes" --out /tmp/bard-s-tale-the-tales-of-the-unknown-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`14aca6e380a0fecfede60825f145dbd31a20b1f5b037b902f714b5d364379693`](14aca6e380a0fecfede60825f145dbd31a20b1f5b037b902f714b5d364379693/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
