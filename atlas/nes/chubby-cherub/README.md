# Chubby Cherub (NES)

Chubby Cherub is an arcade action game released for the NES in North America in 1986. A flying cherub eats food to stay aloft while avoiding dogs whose barks can knock him out of the sky.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/chubby-cherub --rom "/path/to/game.nes" --out /tmp/chubby-cherub-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`4283bdf7efdac14d5c940716d791f8a2de1bce3291c17c1b650a80097bc1bc3b`](4283bdf7efdac14d5c940716d791f8a2de1bce3291c17c1b650a80097bc1bc3b/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
