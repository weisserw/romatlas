# Alien 3 (NES)

Alien 3 is a platformer released for the NES in North America in 1993. Ripley searches a maze of corridors and ventilation shafts for trapped prisoners before time runs out.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/alien-3 --rom "/path/to/game.nes" --out /tmp/alien-3-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`5b616bafd2cc7eaf8e95df7552b084268472dd90d742e4f3fc18c115488530cb`](5b616bafd2cc7eaf8e95df7552b084268472dd90d742e4f3fc18c115488530cb/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
