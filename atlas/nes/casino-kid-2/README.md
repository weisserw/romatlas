# Casino Kid 2 (NES)

Casino Kid 2 is a card game released for the NES in North America in 1993. Players travel around the world to face gambling champions at poker, blackjack and roulette.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/casino-kid-2 --rom "/path/to/game.nes" --out /tmp/casino-kid-2-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`335680fc4829c84db30687b133ce8547e0ce6ce1f157f8f50a76db9358e8abfa`](335680fc4829c84db30687b133ce8547e0ce6ce1f157f8f50a76db9358e8abfa/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
