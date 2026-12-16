# Destiny of an Emperor (NES)

Destiny of an Emperor is a historical role-playing game released for the NES in North America in 1990. Liu Bei recruits generals across ancient China, building an army whose troop counts serve as health in battle.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/destiny-of-an-emperor --rom "/path/to/game.nes" --out /tmp/destiny-of-an-emperor-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`c341bfb5779691bfbcca25741245decdab23649ba4bff8314750ec9ebc01937d`](c341bfb5779691bfbcca25741245decdab23649ba4bff8314750ec9ebc01937d/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
