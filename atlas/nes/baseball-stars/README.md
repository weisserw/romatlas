# Baseball Stars (NES)

Baseball Stars is a baseball management game released for the NES in North America in 1989. Players create teams, sign athletes and spend ticket revenue on improving their roster.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/baseball-stars --rom "/path/to/game.nes" --out /tmp/baseball-stars-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`a71e4cc8a403c25140053c8189ef0884a6876a86bbe310c5fd9a188368f8c2cf`](a71e4cc8a403c25140053c8189ef0884a6876a86bbe310c5fd9a188368f8c2cf/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
