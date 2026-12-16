# Battletoads & Double Dragon: The Ultimate Team (NES)

Battletoads & Double Dragon: The Ultimate Team is a beat ’em up released for the NES in North America in 1993. The Battletoads join Billy and Jimmy Lee for a journey that begins on the hull of a spacecraft.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/battletoads-double-dragon-the-ultimate-team --rom "/path/to/game.nes" --out /tmp/battletoads-double-dragon-the-ultimate-team-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`23dffa731c738111e9fc3f7493b71837c0d29d5cd9b1e8b4208a34003dc3aaf9`](23dffa731c738111e9fc3f7493b71837c0d29d5cd9b1e8b4208a34003dc3aaf9/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
