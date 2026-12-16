# F-117A Stealth Fighter (NES)

F-117A Stealth Fighter is a flight simulation released for the NES in North America in 1992. A cockpit display and mission map guide a stealth aircraft through sorties over enemy territory.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/f-117a-stealth-fighter --rom "/path/to/game.nes" --out /tmp/f-117a-stealth-fighter-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`b8ac6ebe9d5e2326ec0a37486367f55de45e228e855a9998578d70f0a3ccf722`](b8ac6ebe9d5e2326ec0a37486367f55de45e228e855a9998578d70f0a3ccf722/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
