# Bad Street Brawler (NES)

Bad Street Brawler is a beat ’em up released for the NES in North America in 1989. Duke Davis gets a different selection of wrestling moves in each stage as he fights through the streets.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/bad-street-brawler --rom "/path/to/game.nes" --out /tmp/bad-street-brawler-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`be2714f072338f2ca7204be750eaa03daadeb12521e1713cfe54d35b65457700`](be2714f072338f2ca7204be750eaa03daadeb12521e1713cfe54d35b65457700/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
