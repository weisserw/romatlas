# Clash at Demonhead (NES)

Clash at Demonhead is an action adventure released for the NES in North America in 1989. A network of numbered routes lets players choose their path through the mountains and revisit shops for new gear.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/clash-at-demonhead --rom "/path/to/game.nes" --out /tmp/clash-at-demonhead-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`1913226b60916aee9cb2e45c9c5e0d6a658880e41bcd8837b69ff3d8b32fef85`](1913226b60916aee9cb2e45c9c5e0d6a658880e41bcd8837b69ff3d8b32fef85/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
