# Flight of the Intruder (NES)

Flight of the Intruder is a flight simulation released for the NES in North America in 1991. Players plan missions and fly carrier-based aircraft, alternating between the roles of fighter pilot and attack pilot.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/flight-of-the-intruder --rom "/path/to/game.nes" --out /tmp/flight-of-the-intruder-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`7ac70d72fbcbf62091bdaf7c465b4fb9e7efb116990b35f26f07a9cba8571348`](7ac70d72fbcbf62091bdaf7c465b4fb9e7efb116990b35f26f07a9cba8571348/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
