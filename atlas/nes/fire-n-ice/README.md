# Fire 'n Ice (NES)

Fire 'n Ice is a puzzle game released for the NES in North America in 1993. Dana creates and removes blocks of ice to put out every flame in a room without trapping himself.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/fire-n-ice --rom "/path/to/game.nes" --out /tmp/fire-n-ice-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`1a23c342ab4fee3f65d19c065a5a2279c450fee9af4236ebf2e83daf66d89dfd`](1a23c342ab4fee3f65d19c065a5a2279c450fee9af4236ebf2e83daf66d89dfd/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
