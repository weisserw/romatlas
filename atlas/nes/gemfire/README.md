# Gemfire (NES)

Gemfire is a fantasy strategy game released for the NES in North America in 1992. Rival noble families recruit mythical creatures to help them conquer provinces and reunite a divided kingdom.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/gemfire --rom "/path/to/game.nes" --out /tmp/gemfire-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`b8d6a19a7b69ae214698f1944fff8de12f318b22ca6f64d120e737b599cbd811`](b8d6a19a7b69ae214698f1944fff8de12f318b22ca6f64d120e737b599cbd811/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
