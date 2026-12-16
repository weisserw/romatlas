# Captain Planet and The Planeteers (NES)

Captain Planet and The Planeteers is an environmental action game released for the NES in North America in 1991. The Planeteers pilot vehicles through hazards before Captain Planet takes on the villains in person.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/captain-planet-and-the-planeteers --rom "/path/to/game.nes" --out /tmp/captain-planet-and-the-planeteers-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`9bee98299d081e9cf4218c54ac2eb361670335abfa401592851c313a5aa7555a`](9bee98299d081e9cf4218c54ac2eb361670335abfa401592851c313a5aa7555a/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
