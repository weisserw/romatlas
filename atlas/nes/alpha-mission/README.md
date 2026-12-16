# Alpha Mission (NES)

Alpha Mission is a vertical shooter released for the NES in North America in 1987. Players collect separate power-ups for attacks against airborne enemies and targets on the ground.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/alpha-mission --rom "/path/to/game.nes" --out /tmp/alpha-mission-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`9f915b15984b93637f3155a6830db3430b0aae4eed3d09852930bb30f1786981`](9f915b15984b93637f3155a6830db3430b0aae4eed3d09852930bb30f1786981/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
