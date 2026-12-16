# Darkman (NES)

Darkman is an action platformer released for the NES in North America in 1991. Darkman takes photographs to create disguises that let him impersonate his enemies for a limited time.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/darkman --rom "/path/to/game.nes" --out /tmp/darkman-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`4e7dc74fe61eb443123d72d3412d88088723d584338b10245e33b4a6b647ecc8`](4e7dc74fe61eb443123d72d3412d88088723d584338b10245e33b4a6b647ecc8/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
