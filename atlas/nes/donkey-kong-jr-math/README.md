# Donkey Kong Jr. Math (NES)

Donkey Kong Jr. Math is an educational game released for the NES in North America in 1986. Players climb vines to collect numbers and arithmetic operators that produce a target value.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/donkey-kong-jr-math --rom "/path/to/game.nes" --out /tmp/donkey-kong-jr-math-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`263e5e9602943cfcb28c4d4492375a0e103c1d46c6f641ffab4da6f1f8422b4a`](263e5e9602943cfcb28c4d4492375a0e103c1d46c6f641ffab4da6f1f8422b4a/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
