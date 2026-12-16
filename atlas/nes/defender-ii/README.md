# Defender II (NES)

Defender II is an arcade shooter released for the NES in North America in 1988. A ship patrols a looping landscape, trying to stop alien craft from carrying away the people below.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/defender-ii --rom "/path/to/game.nes" --out /tmp/defender-ii-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`dbc69122c8d84af7f026e2612cbd0713ce371954e2401610f2acb7aa51dd95e0`](dbc69122c8d84af7f026e2612cbd0713ce371954e2401610f2acb7aa51dd95e0/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
