# The Magic of Scheherazade (NES)

The Magic of Scheherazade is an action RPG released for the NES in the United States in 1989. Players fight monsters in real time as they explore, then choose two companions for turn-based encounters where certain teams unlock special formations.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/magic-of-scheherazade-the --rom "/path/to/game.nes" --out /tmp/magic-of-scheherazade-the-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`14bdedf0795eaa207e9e9346fd506b22d8035a7443779bfd87caeecd61bc408a`](14bdedf0795eaa207e9e9346fd506b22d8035a7443779bfd87caeecd61bc408a/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
