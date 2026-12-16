# Batman Returns (NES)

Batman Returns is a beat ’em up released for the NES in North America in 1993. Batman battles the Red Triangle Circus Gang through the streets of Gotham in an adaptation of the film.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/batman-returns --rom "/path/to/game.nes" --out /tmp/batman-returns-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`9a38552714c657fe56ada8e7ac9f04b130f94a3bd957957c7a92debc8d17752b`](9a38552714c657fe56ada8e7ac9f04b130f94a3bd957957c7a92debc8d17752b/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
