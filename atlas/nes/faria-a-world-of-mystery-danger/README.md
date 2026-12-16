# Faria: A World of Mystery & Danger! (NES)

Faria: A World of Mystery & Danger! is an action role-playing game released for the NES in North America in 1991. A warrior travels between towns and battles monsters in real time while exploring a series of maze-like towers.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/faria-a-world-of-mystery-danger --rom "/path/to/game.nes" --out /tmp/faria-a-world-of-mystery-danger-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`e08b1f735d54a42846e17e2b4ce735430f57f9bf06d455c1f70a9d815eadf896`](e08b1f735d54a42846e17e2b4ce735430f57f9bf06d455c1f70a9d815eadf896/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
