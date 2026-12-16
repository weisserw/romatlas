# Cool World (NES)

Cool World is a platformer released for the NES in North America in 1993. Comic artist Jack Deebs explores a cartoon world, using a pen to capture troublesome doodles.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/cool-world --rom "/path/to/game.nes" --out /tmp/cool-world-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`57dbc3139488f3edc9510b25220c03ac17a52d5a5478b312b10cf239013d86b0`](57dbc3139488f3edc9510b25220c03ac17a52d5a5478b312b10cf239013d86b0/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
