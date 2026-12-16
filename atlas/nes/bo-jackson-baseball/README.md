# Bo Jackson Baseball (NES)

Bo Jackson Baseball is a baseball game released for the NES in North America in 1991. Players choose lineups and direct the action from the batter’s box to the outfield, with Bo Jackson appearing as a star player.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/bo-jackson-baseball --rom "/path/to/game.nes" --out /tmp/bo-jackson-baseball-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`704cc53559abc5916fb136b4b85381eb4eb60f822252f9963e0482904807dc1c`](704cc53559abc5916fb136b4b85381eb4eb60f822252f9963e0482904807dc1c/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
