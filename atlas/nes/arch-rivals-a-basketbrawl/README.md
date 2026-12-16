# Arch Rivals: A Basketbrawl! (NES)

Arch Rivals: A Basketbrawl! is an arcade basketball game released for the NES in North America in 1990. In two-on-two matches, players can punch the ball loose and trip over debris on the court.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/arch-rivals-a-basketbrawl --rom "/path/to/game.nes" --out /tmp/arch-rivals-a-basketbrawl-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`a1c8ee70e27f7718cb4e82e82e6f181294ce27b20458adacc5a88159fa699e55`](a1c8ee70e27f7718cb4e82e82e6f181294ce27b20458adacc5a88159fa699e55/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
