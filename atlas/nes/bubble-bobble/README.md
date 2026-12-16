# Bubble Bobble (NES)

Bubble Bobble is an arcade platformer released for the NES in North America in 1988. Two little dragons trap enemies in bubbles, then pop them to turn their captives into fruit and other bonuses.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/bubble-bobble --rom "/path/to/game.nes" --out /tmp/bubble-bobble-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`fc521e891d074369d67579fd56617460b9c9949dec67cc4a37d46b4e4bb09d29`](fc521e891d074369d67579fd56617460b9c9949dec67cc4a37d46b4e4bb09d29/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
