# Bad News Baseball (NES)

Bad News Baseball is a baseball game released for the NES in North America in 1990. Cartoon rabbits umpire the games, and close plays trigger animated cutaways.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/bad-news-baseball --rom "/path/to/game.nes" --out /tmp/bad-news-baseball-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`90afc676fdc2aa24a759c60b33d9ba951def117f3db3ab73bacda43aefe8513a`](90afc676fdc2aa24a759c60b33d9ba951def117f3db3ab73bacda43aefe8513a/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
