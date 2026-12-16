# Bases Loaded 3 (NES)

Bases Loaded 3 is a baseball simulation released for the NES in North America in 1991. An evaluation system grades play during a game, challenging players to earn a perfect score as well as win.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/bases-loaded-3 --rom "/path/to/game.nes" --out /tmp/bases-loaded-3-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`67e6d0ac86c239efe3b891a9476b49c0a7d290b592d8b08b6bc88ffcca2dd06a`](67e6d0ac86c239efe3b891a9476b49c0a7d290b592d8b08b6bc88ffcca2dd06a/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
