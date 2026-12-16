# Bump'n'Jump (NES)

Bump'n'Jump is an overhead racing game released for the NES in North America in 1988. Drivers ram rivals off the road and build up enough speed to jump over gaps in the highway.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/bump-n-jump --rom "/path/to/game.nes" --out /tmp/bump-n-jump-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`a6268aaed181bc2e58de599c89f3a70263feb069ff6c6b5fed926bea8f386c29`](a6268aaed181bc2e58de599c89f3a70263feb069ff6c6b5fed926bea8f386c29/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
