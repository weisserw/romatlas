# Marble Madness (NES)

Marble Madness is an arcade racing game released for the US NES in 1989. One or two players guide marbles through six isometric obstacle courses and can choose between two control angles for steering.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/marble-madness --rom "/path/to/game.nes" --out /tmp/marble-madness-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`e9d16ef89312839afb8df4dc834e77d7eb4b3e468ff6db4b03a41d6156b4ec9b`](e9d16ef89312839afb8df4dc834e77d7eb4b3e468ff6db4b03a41d6156b4ec9b/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
