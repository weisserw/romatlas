# Mendel Palace (NES)

Mendel Palace is an action puzzle game released for the NES in the United States in 1990. Players flip floor panels under moving dolls to send them crashing into walls.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/mendel-palace --rom "/path/to/game.nes" --out /tmp/mendel-palace-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`78f80948338e1c70cdb52f167b9f7d4ec6a1758ffa081a57da36b4dc669a7d06`](78f80948338e1c70cdb52f167b9f7d4ec6a1758ffa081a57da36b4dc669a7d06/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
