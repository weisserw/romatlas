# Magic Johnson's Fast Break (NES)

Magic Johnson's Fast Break is a two-on-two basketball game released for the NES in the United States in 1990. In single-player games, beating a tougher computer opponent earns your team a bigger salary bonus.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/magic-johnson-s-fast-break --rom "/path/to/game.nes" --out /tmp/magic-johnson-s-fast-break-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`49604bf5cfb87a089d2c9f105a36c981495f4f8c80655bba410159d72bb7ba5e`](49604bf5cfb87a089d2c9f105a36c981495f4f8c80655bba410159d72bb7ba5e/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
