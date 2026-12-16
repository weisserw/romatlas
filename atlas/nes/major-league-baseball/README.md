# Major League Baseball (NES)

Major League Baseball is a baseball simulation released for the NES in the United States in 1988. You can manage any of the 26 major league teams and use individual player statistics to choose your starting pitcher and batting order.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/major-league-baseball --rom "/path/to/game.nes" --out /tmp/major-league-baseball-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`d97672de71c90db952c76105802393bce3536710afe00c40ed8f99838a19da4f`](d97672de71c90db952c76105802393bce3536710afe00c40ed8f99838a19da4f/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
