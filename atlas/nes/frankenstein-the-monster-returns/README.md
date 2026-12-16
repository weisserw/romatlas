# Frankenstein: The Monster Returns (NES)

Frankenstein: The Monster Returns is a side-scrolling action game released for the NES in the United States in 1991. The player punches, kicks and picks up weapons on the way to rescuing Emily from the revived monster, facing bosses who speak through animated portraits before they fight.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/frankenstein-the-monster-returns --rom "/path/to/game.nes" --out /tmp/frankenstein-the-monster-returns-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`efc35bb1bc0998a59f86c6a3f499a8b4b779f66b131020380ceeab2e7d8e7f03`](efc35bb1bc0998a59f86c6a3f499a8b4b779f66b131020380ceeab2e7d8e7f03/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
