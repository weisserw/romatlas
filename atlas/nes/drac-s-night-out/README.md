# Drac's Night Out (NES)

Drac's Night Out is an unreleased NES platformer. Dracula wakes at sunset and races to reach Mina before sunrise, with a pair of sneakers helping him leap across obstacles.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/drac-s-night-out --rom "/path/to/game.nes" --out /tmp/drac-s-night-out-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`3434bf261097c4ec773123ff9e4a17df2133bef90f92665133ff803893a22ffc`](3434bf261097c4ec773123ff9e4a17df2133bef90f92665133ff803893a22ffc/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
