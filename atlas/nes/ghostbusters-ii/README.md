# Ghostbusters II (NES)

Ghostbusters II is an arcade action game released for the NES in North America in 1990. The Ghostbusters patrol New York on foot and in Ecto-1 before taking control of the Statue of Liberty.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/ghostbusters-ii --rom "/path/to/game.nes" --out /tmp/ghostbusters-ii-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`84f7e9fa258e7bf123023c17187f26c24e8b512b68ddf8371e29e6f895f11bae`](84f7e9fa258e7bf123023c17187f26c24e8b512b68ddf8371e29e6f895f11bae/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
