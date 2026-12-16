# Cowboy Kid (NES)

Cowboy Kid is a Western adventure released for the NES in North America in 1992. One or two players explore frontier towns, taking odd jobs and hunting outlaws to earn a sheriff’s badge.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/cowboy-kid --rom "/path/to/game.nes" --out /tmp/cowboy-kid-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`f020fe862165676f4874a400f0952149445d260a6c7768f7a99ca3e3dc53a79d`](f020fe862165676f4874a400f0952149445d260a6c7768f7a99ca3e3dc53a79d/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
