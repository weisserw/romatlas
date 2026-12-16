# Code Name: Viper (NES)

Code Name: Viper is a side-scrolling action game released for the NES in North America in 1990. An undercover agent searches behind doors for hostages and clues to a drug syndicate’s operations.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/code-name-viper --rom "/path/to/game.nes" --out /tmp/code-name-viper-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`0ee526011a65f595ca01308464db7372f29b108918ef32e845b784c26fe4179d`](0ee526011a65f595ca01308464db7372f29b108918ef32e845b784c26fe4179d/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
