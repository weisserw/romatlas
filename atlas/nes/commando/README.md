# Commando (NES)

Commando is a vertical action game released for the NES in North America in 1986. A lone soldier advances up the screen through enemy territory, crossing bridges and breaking through fortified gates.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/commando --rom "/path/to/game.nes" --out /tmp/commando-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`42664d5b34381a00f6d92214620a73ab851c8679c7a805a1f4239b8e9b1726e5`](42664d5b34381a00f6d92214620a73ab851c8679c7a805a1f4239b8e9b1726e5/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
