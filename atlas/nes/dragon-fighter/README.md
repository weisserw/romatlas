# Dragon Fighter (NES)

Dragon Fighter is a fantasy action game released for the NES in North America in 1992. A warrior builds up a transformation gauge by defeating enemies, then turns into a dragon for stretches of flying combat.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/dragon-fighter --rom "/path/to/game.nes" --out /tmp/dragon-fighter-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`d5605b1c37273bcffc6a48b840d9624877f78f497a779b41850f66b4bec4c5f0`](d5605b1c37273bcffc6a48b840d9624877f78f497a779b41850f66b4bec4c5f0/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
