# Crash 'n the Boys: Street Challenge (NES)

Crash 'n the Boys: Street Challenge is a sports game released for the NES in North America in 1992. Rival school teams compete in street events such as a rooftop race and a hammer throw played like golf.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/crash-n-the-boys-street-challenge --rom "/path/to/game.nes" --out /tmp/crash-n-the-boys-street-challenge-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`62fbd4f140be7820bcad6ed76dab345d20d5acf6b1974bd5490360c501d89428`](62fbd4f140be7820bcad6ed76dab345d20d5acf6b1974bd5490360c501d89428/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
