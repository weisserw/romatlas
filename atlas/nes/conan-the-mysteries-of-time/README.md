# Conan: The Mysteries of Time (NES)

Conan: The Mysteries of Time is a fantasy platformer released for the NES in North America in 1991. Conan crosses a succession of puzzle-filled rooms, collecting items and finding routes past traps.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/conan-the-mysteries-of-time --rom "/path/to/game.nes" --out /tmp/conan-the-mysteries-of-time-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`8124ff905ef374e1e1eed36994961bc04dc005bb0081a1ba620b2ec95ca7650b`](8124ff905ef374e1e1eed36994961bc04dc005bb0081a1ba620b2ec95ca7650b/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
