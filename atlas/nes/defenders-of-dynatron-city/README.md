# Defenders of Dynatron City (NES)

Defenders of Dynatron City is a superhero action game released for the NES in North America in 1992. Players switch among heroes with unusual powers to defend a city populated by mutants.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/defenders-of-dynatron-city --rom "/path/to/game.nes" --out /tmp/defenders-of-dynatron-city-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`7ed3cc2581a596d5ff3a0905fb9a5830e24e485923770f4651d32c2b258e251f`](7ed3cc2581a596d5ff3a0905fb9a5830e24e485923770f4651d32c2b258e251f/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
