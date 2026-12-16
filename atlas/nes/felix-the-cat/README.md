# Felix the Cat (NES)

Felix the Cat is a platformer released for the NES in North America in 1992. Felix collects magic bags that transform his vehicle and abilities as he travels over land, underwater and through the air.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/felix-the-cat --rom "/path/to/game.nes" --out /tmp/felix-the-cat-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`0a20d72e1addcf10f9d32966ee6c6efc4a123a4e37d409fe4c315b446c963b3b`](0a20d72e1addcf10f9d32966ee6c6efc4a123a4e37d409fe4c315b446c963b3b/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
