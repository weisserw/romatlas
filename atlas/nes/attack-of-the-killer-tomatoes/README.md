# Attack of the Killer Tomatoes (NES)

Attack of the Killer Tomatoes is a platformer released for the NES in North America in 1992. Chad Finletter jumps on mutant tomatoes as he makes his way through San Zucchini to stop Dr. Gangreen.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/attack-of-the-killer-tomatoes --rom "/path/to/game.nes" --out /tmp/attack-of-the-killer-tomatoes-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`375f98a1cc3d40d5b5fb529abfe66cdd8320e12eb438e82efaa9e338d7a2f48d`](375f98a1cc3d40d5b5fb529abfe66cdd8320e12eb438e82efaa9e338d7a2f48d/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
