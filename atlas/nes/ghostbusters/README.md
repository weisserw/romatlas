# Ghostbusters (NES)

Ghostbusters is an action and management game released for the NES in North America in 1988. Players buy equipment, drive to haunted buildings and catch ghosts to earn enough money for a showdown at the temple.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/ghostbusters --rom "/path/to/game.nes" --out /tmp/ghostbusters-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`a5333c0df5f964b353dd3029781e3a31986161e73405f3bff1a64651852c5752`](a5333c0df5f964b353dd3029781e3a31986161e73405f3bff1a64651852c5752/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
