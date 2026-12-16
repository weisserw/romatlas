# Bandit Kings of Ancient China (NES)

Bandit Kings of Ancient China is a historical strategy game released for the NES in North America in 1990. Outlaws recruit followers and govern territories in Song dynasty China as they build a force to confront Gao Qiu.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/bandit-kings-of-ancient-china --rom "/path/to/game.nes" --out /tmp/bandit-kings-of-ancient-china-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`0fdf23e58b2409edf0a1372b109b47afcc935c7a7a38961519a188599f931257`](0fdf23e58b2409edf0a1372b109b47afcc935c7a7a38961519a188599f931257/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
