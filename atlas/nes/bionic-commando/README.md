# Bionic Commando (NES)

Bionic Commando is an action platformer released for the NES in North America in 1988. The hero has no conventional jump. Instead, a mechanical arm lets him swing across gaps and pull himself onto ledges.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/bionic-commando --rom "/path/to/game.nes" --out /tmp/bionic-commando-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`f5f1e212b70e858b3b0257161bc4c25a390602dacd12d5c0877a971ce8a18567`](f5f1e212b70e858b3b0257161bc4c25a390602dacd12d5c0877a971ce8a18567/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
