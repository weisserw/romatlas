# Darkwing Duck (NES)

Darkwing Duck is a platformer released for the NES in North America in 1992. The masked duck patrols St. Canard, hanging from hooks and ledges and using his cape to deflect attacks.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/darkwing-duck --rom "/path/to/game.nes" --out /tmp/darkwing-duck-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`b7fff97f34d7142765685c6505ad54285cfd7e847e6943bc53e432c4f25fa49c`](b7fff97f34d7142765685c6505ad54285cfd7e847e6943bc53e432c4f25fa49c/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
