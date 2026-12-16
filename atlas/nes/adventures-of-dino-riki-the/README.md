# Adventures of Dino Riki (NES)

Adventures of Dino Riki is a vertical action game released for the NES in North America in 1989. A prehistoric hero races across rivers and fields, jumping between stepping stones and collecting increasingly powerful attacks.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/adventures-of-dino-riki-the --rom "/path/to/game.nes" --out /tmp/adventures-of-dino-riki-the-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`c87b788f27ea4cfc01ff6c1a1e032a92f52c5f14e92a2690234b1a561316191a`](c87b788f27ea4cfc01ff6c1a1e032a92f52c5f14e92a2690234b1a561316191a/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
