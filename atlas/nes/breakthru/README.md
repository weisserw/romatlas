# BreakThru (NES)

BreakThru is a side-scrolling driving game released for the NES in North America in 1987. An armored vehicle leaps over hazards and fights through enemy territory to recover a stolen aircraft.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/breakthru --rom "/path/to/game.nes" --out /tmp/breakthru-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`a2edc6b1aebe219dc95524068022289d16ae5c91aba2e70887ae0475c2c08d68`](a2edc6b1aebe219dc95524068022289d16ae5c91aba2e70887ae0475c2c08d68/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
