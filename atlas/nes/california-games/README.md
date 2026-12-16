# California Games (NES)

California Games is a sports collection released for the NES in North America in 1989. Events include surfing, BMX biking and a half-pipe competition, each with its own controls and scoring system.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/california-games --rom "/path/to/game.nes" --out /tmp/california-games-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`8e32ae844f18a7f0c0e7731c1e620d2fbfcf1490eefbe707b664d63cd13a6eed`](8e32ae844f18a7f0c0e7731c1e620d2fbfcf1490eefbe707b664d63cd13a6eed/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
