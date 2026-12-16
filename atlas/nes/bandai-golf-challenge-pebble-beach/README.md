# Bandai Golf: Challenge Pebble Beach (NES)

Bandai Golf: Challenge Pebble Beach is a golf simulation released for the NES in North America in 1989. Players judge wind, club selection and the slope of the greens across the eighteen holes of Pebble Beach.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/bandai-golf-challenge-pebble-beach --rom "/path/to/game.nes" --out /tmp/bandai-golf-challenge-pebble-beach-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`38bb5e24ad2ddf1cbac99e85284585bb1150a89b5f661d822ce903abba58c43e`](38bb5e24ad2ddf1cbac99e85284585bb1150a89b5f661d822ce903abba58c43e/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
