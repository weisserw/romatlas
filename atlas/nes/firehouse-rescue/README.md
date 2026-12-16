# Fisher-Price: Firehouse Rescue (NES)

Fisher-Price: Firehouse Rescue is a rescue game released for the NES in North America in 1992. Players steer a fire engine through a street maze and then position a ladder to rescue people from windows.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/firehouse-rescue --rom "/path/to/game.nes" --out /tmp/firehouse-rescue-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`bca0162d9d6fc1d97ee8fc92ddb329c59b32af316707aab7bdd9cc96f39ab6cd`](bca0162d9d6fc1d97ee8fc92ddb329c59b32af316707aab7bdd9cc96f39ab6cd/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
