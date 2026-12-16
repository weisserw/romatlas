# Bill Elliott's NASCAR Challenge (NES)

Bill Elliott's NASCAR Challenge is a racing simulation released for the NES in North America in 1991. Drivers tune their cars for oval tracks and road courses, then compete from a cockpit perspective.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/bill-elliott-s-nascar-challenge --rom "/path/to/game.nes" --out /tmp/bill-elliott-s-nascar-challenge-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`09a213971a9999a340b61eeb1e98b02b4e84eedd3311ca7c456ccded11e659c3`](09a213971a9999a340b61eeb1e98b02b4e84eedd3311ca7c456ccded11e659c3/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
