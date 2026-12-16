# Advanced Dungeons & Dragons: Heroes of the Lance (NES)

Advanced Dungeons & Dragons: Heroes of the Lance is a side-scrolling role-playing game released for the NES in North America in 1991. A party of eight heroes ventures into the ruins of Xak Tsaroth. Switching the lead character changes the abilities available in combat.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/advanced-dungeons-dragons-heroes-of-the-lance --rom "/path/to/game.nes" --out /tmp/advanced-dungeons-dragons-heroes-of-the-lance-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`a2ae47c68eae003698dfee57ab29e64560785e1637699e05ce99d913e646ac39`](a2ae47c68eae003698dfee57ab29e64560785e1637699e05ce99d913e646ac39/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
