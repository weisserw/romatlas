# American Gladiators (NES)

American Gladiators is a sports game released for the NES in North America in 1991. Contestants face the television show’s gladiators in events such as Joust and The Wall before tackling the Eliminator.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/american-gladiators --rom "/path/to/game.nes" --out /tmp/american-gladiators-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`467f41a763eade95945e095316f7495ed3f6a033011407f1c0af2a0fab819d28`](467f41a763eade95945e095316f7495ed3f6a033011407f1c0af2a0fab819d28/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
