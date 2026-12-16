# Bases Loaded (NES)

Bases Loaded is a baseball simulation released for the NES in North America in 1988. A camera behind the pitcher frames each at-bat, with a separate overhead view for fielding.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/bases-loaded --rom "/path/to/game.nes" --out /tmp/bases-loaded-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`ca0c8372a20cf3cea17fd6c9f460789662fa5c3f1411e8a4af2d9fab12c141cd`](ca0c8372a20cf3cea17fd6c9f460789662fa5c3f1411e8a4af2d9fab12c141cd/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
