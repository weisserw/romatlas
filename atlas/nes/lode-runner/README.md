# Lode Runner (NES)

Lode Runner is a puzzle platformer released for the NES in the United States in 1987. As you collect gold, you can dig temporary holes in brick floors to trap guards or open a route to a lower platform.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/lode-runner --rom "/path/to/game.nes" --out /tmp/lode-runner-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`fab50c2e96710ca620710e719c72bbd2ef71cd854f8b2ae1348314bc10d421d9`](fab50c2e96710ca620710e719c72bbd2ef71cd854f8b2ae1348314bc10d421d9/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
