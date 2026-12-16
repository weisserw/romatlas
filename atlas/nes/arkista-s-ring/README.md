# Arkista's Ring (NES)

Arkista's Ring is an overhead action adventure released for the NES in North America in 1990. Christine searches for a stolen elven ring, clearing rooms of monsters to uncover keys and items.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/arkista-s-ring --rom "/path/to/game.nes" --out /tmp/arkista-s-ring-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`b51252bc28ea52ac5c289ce5dda2be572cfec959e6a633068295ec074cc0e65a`](b51252bc28ea52ac5c289ce5dda2be572cfec959e6a633068295ec074cc0e65a/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
