# Cobra Command (NES)

Cobra Command is a helicopter action game released for the NES in North America in 1988. Pilots fly through side-scrolling missions, landing near hostages to take them aboard.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/cobra-command --rom "/path/to/game.nes" --out /tmp/cobra-command-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`4a8b649b8ef253e178875f1a3f3614e16ac46484d8d49bb3ef7ff8f41633c818`](4a8b649b8ef253e178875f1a3f3614e16ac46484d8d49bb3ef7ff8f41633c818/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
