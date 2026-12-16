# Mad Max (NES)

Mad Max is an action game released for the NES in the United States in 1990. Max explores the wasteland by car and on foot, trading food and water for a pass to enter the demolition arena.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/mad-max --rom "/path/to/game.nes" --out /tmp/mad-max-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`9a617ecbf1895195d9c3ef0abebd1d860f703d44e6a0e198b1789187cfebaf94`](9a617ecbf1895195d9c3ef0abebd1d860f703d44e6a0e198b1789187cfebaf94/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
