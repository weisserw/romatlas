# Dirty Harry: The War Against Drugs (NES)

Dirty Harry: The War Against Drugs is a side-scrolling action game released for the NES in North America in 1990. Inspector Callahan searches San Francisco buildings for clues and questions suspects on the trail of a crime boss.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/dirty-harry-the-war-against-drugs --rom "/path/to/game.nes" --out /tmp/dirty-harry-the-war-against-drugs-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`e667b9dc03006f44b3b3ec3201d95fe4f4c3dd98bcf0510cafd7af50636663be`](e667b9dc03006f44b3b3ec3201d95fe4f4c3dd98bcf0510cafd7af50636663be/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
