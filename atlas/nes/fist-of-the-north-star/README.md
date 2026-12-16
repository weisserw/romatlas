# Fist of the North Star (NES)

Fist of the North Star is a martial arts action game released for the NES in North America in 1989. Kenshiro travels through a post-apocalyptic world, striking enemies at their pressure points.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/fist-of-the-north-star --rom "/path/to/game.nes" --out /tmp/fist-of-the-north-star-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`f071212ea9c60ca3123638cf18fe8a697d4087259521971b0a0f0e4592270674`](f071212ea9c60ca3123638cf18fe8a697d4087259521971b0a0f0e4592270674/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
