# G.I. Joe: The Atlantis Factor (NES)

G.I. Joe: The Atlantis Factor is an action platformer released for the NES in North America in 1992. Players assemble a team of Joe operatives as they travel across a branching map in pursuit of Cobra Commander.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/g-i-joe-the-atlantis-factor --rom "/path/to/game.nes" --out /tmp/g-i-joe-the-atlantis-factor-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`85933c94bec475d676d93ffbbe0e0097f645c63af9bd11bc5ace15ac0d5150e1`](85933c94bec475d676d93ffbbe0e0097f645c63af9bd11bc5ace15ac0d5150e1/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
