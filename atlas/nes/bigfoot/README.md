# Bigfoot (NES)

Bigfoot is a monster truck game released for the NES in North America in 1990. Drivers race across the country, upgrading their trucks for events such as car crushing and mud bogging.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/bigfoot --rom "/path/to/game.nes" --out /tmp/bigfoot-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`3845e173d2fa31fa2f621c37c78ecd649137d4f4781761dc4fa463e27132ed14`](3845e173d2fa31fa2f621c37c78ecd649137d4f4781761dc4fa463e27132ed14/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
