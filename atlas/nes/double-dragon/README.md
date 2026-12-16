# Double Dragon (NES)

Double Dragon is a beat ’em up released for the NES in North America in 1988. Billy Lee fights through the streets to rescue Marian, gaining experience that unlocks new moves.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/double-dragon --rom "/path/to/game.nes" --out /tmp/double-dragon-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`e00583f6db4cf3709416e93c5c9e5cafe92fbde9a3a1da34cd30770c5d20a2d9`](e00583f6db4cf3709416e93c5c9e5cafe92fbde9a3a1da34cd30770c5d20a2d9/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
