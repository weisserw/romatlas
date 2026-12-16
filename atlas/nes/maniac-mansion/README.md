# Maniac Mansion (NES)

Maniac Mansion is a point-and-click adventure released for the NES in the United States in 1990. You choose two friends to join Dave on a rescue mission, and their different skills change how you can solve the mansion's puzzles.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/maniac-mansion --rom "/path/to/game.nes" --out /tmp/maniac-mansion-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`380b8c3f736b2df0aa6dd83ab27c82982668ad4ef7e411c1e2b93bec3249d75a`](380b8c3f736b2df0aa6dd83ab27c82982668ad4ef7e411c1e2b93bec3249d75a/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
