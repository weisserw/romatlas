# Flying Warriors (NES)

Flying Warriors is a martial arts adventure released for the NES in North America in 1991. Players explore stages as a human fighter and transform into a superhero for battles against supernatural foes.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/flying-warriors --rom "/path/to/game.nes" --out /tmp/flying-warriors-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`0e65e078ad6d27adc602243b34e92777bdb0204f07ca5049d92bfc5c16d4e4a6`](0e65e078ad6d27adc602243b34e92777bdb0204f07ca5049d92bfc5c16d4e4a6/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
