# Cyberball (NES)

Cyberball is a futuristic football game released for the NES in North America in 1992. Robot teams pass a ball that grows hotter with each play and can explode if they fail to advance it.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/cyberball --rom "/path/to/game.nes" --out /tmp/cyberball-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`e49ccdd3513dc4358a9d69f9974dfd1117434355f42ec155202ed1994613b505`](e49ccdd3513dc4358a9d69f9974dfd1117434355f42ec155202ed1994613b505/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
