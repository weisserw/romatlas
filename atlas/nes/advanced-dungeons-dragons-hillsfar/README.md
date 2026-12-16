# Advanced Dungeons & Dragons: Hillsfar (NES)

Advanced Dungeons & Dragons: Hillsfar is a role-playing game released for the NES in North America in 1993. Guild missions take adventurers from the city streets to horseback obstacle courses, mazes and arena bouts.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/advanced-dungeons-dragons-hillsfar --rom "/path/to/game.nes" --out /tmp/advanced-dungeons-dragons-hillsfar-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`f6406ceb6b66aea0d33f8f6e170914e413504d1b44b8f6e72d395f43ad18fdc2`](f6406ceb6b66aea0d33f8f6e170914e413504d1b44b8f6e72d395f43ad18fdc2/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
