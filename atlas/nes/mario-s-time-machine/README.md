# Mario's Time Machine (NES)

Mario's Time Machine is an educational platformer released for the NES in the United States in 1994. Players use the Timulator to return artifacts from Bowser's museum to their rightful places in history.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/mario-s-time-machine --rom "/path/to/game.nes" --out /tmp/mario-s-time-machine-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`593d549b75636a7bd549627f1539329c7e37fc4a4ea464eff6575f663092acbf`](593d549b75636a7bd549627f1539329c7e37fc4a4ea464eff6575f663092acbf/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
