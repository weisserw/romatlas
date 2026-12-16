# The Bugs Bunny Birthday Blowout (NES)

The Bugs Bunny Birthday Blowout is a platformer released for the NES in North America in 1990. Bugs Bunny swings a mallet at obstacles and familiar cartoon rivals on his way to his birthday party.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/bugs-bunny-birthday-blowout-the --rom "/path/to/game.nes" --out /tmp/bugs-bunny-birthday-blowout-the-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`ef10ad586f75c51d6a3021f4419bbbae2b3772f0c9801e0df29cf5e95869eeea`](ef10ad586f75c51d6a3021f4419bbbae2b3772f0c9801e0df29cf5e95869eeea/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
