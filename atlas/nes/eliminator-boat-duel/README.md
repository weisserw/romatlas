# Eliminator Boat Duel (NES)

Eliminator Boat Duel is a racing game released for the NES in North America in 1991. Powerboat pilots race for prize money that pays for repairs and upgrades between events.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/eliminator-boat-duel --rom "/path/to/game.nes" --out /tmp/eliminator-boat-duel-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`9820714c84278565d52140a07a7efabf815b1e61e1c3066afd3a4dff2e2b68d6`](9820714c84278565d52140a07a7efabf815b1e61e1c3066afd3a4dff2e2b68d6/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
