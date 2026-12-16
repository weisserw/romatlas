# Anticipation (NES)

Anticipation is a party game released for the NES in North America in 1988. Up to four players race to identify pictures as a pencil draws them one line at a time.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/anticipation --rom "/path/to/game.nes" --out /tmp/anticipation-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`08d35ef1cfd3babc5e874162f53fad6db73ba943402590f465eb1a8bdb8fe91b`](08d35ef1cfd3babc5e874162f53fad6db73ba943402590f465eb1a8bdb8fe91b/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
