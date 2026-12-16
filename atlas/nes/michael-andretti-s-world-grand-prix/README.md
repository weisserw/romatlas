# Michael Andretti's World GP (NES)

Michael Andretti's World GP is a racing game released for the NES in the United States in 1990. Before a race, Andretti offers advice on where to brake and when to downshift for the turns on each circuit.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/michael-andretti-s-world-grand-prix --rom "/path/to/game.nes" --out /tmp/michael-andretti-s-world-grand-prix-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`618cc3e839e0747eabc863c41326b309324cfd5d23654f7bfb204264b686f59c`](618cc3e839e0747eabc863c41326b309324cfd5d23654f7bfb204264b686f59c/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
