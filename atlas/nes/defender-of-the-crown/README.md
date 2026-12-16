# Defender of the Crown (NES)

Defender of the Crown is a medieval strategy game released for the NES in North America in 1989. Rival lords vie for control of England through alliances, jousting tournaments and castle sieges.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/defender-of-the-crown --rom "/path/to/game.nes" --out /tmp/defender-of-the-crown-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`7d4733549fb9a4976e908082c468739438de08974c7699debc992fd0b59f1cf0`](7d4733549fb9a4976e908082c468739438de08974c7699debc992fd0b59f1cf0/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
