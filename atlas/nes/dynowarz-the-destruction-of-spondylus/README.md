# Dynowarz: The Destruction of Spondylus (NES)

Dynowarz: The Destruction of Spondylus is a science fiction action game released for the NES in North America in 1990. Players pilot a giant robotic dinosaur across alien landscapes and leave the cockpit to explore bases on foot.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/dynowarz-the-destruction-of-spondylus --rom "/path/to/game.nes" --out /tmp/dynowarz-the-destruction-of-spondylus-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`3af96bf4ff4e9bfc3c06cceaab4e75bd40b131e7eddf5a5b353d49bab6dc4a0f`](3af96bf4ff4e9bfc3c06cceaab4e75bd40b131e7eddf5a5b353d49bab6dc4a0f/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
