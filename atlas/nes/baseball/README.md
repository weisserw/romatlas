# Baseball (NES)

Baseball is a sports simulation released for the NES in North America in 1985. One or two players choose from six teams and take turns pitching, batting and fielding over nine innings.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/baseball --rom "/path/to/game.nes" --out /tmp/baseball-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`421399f2ae56d6358f3020349590d121a2f5a51fcf1f296644ce3e3f7f4ce542`](421399f2ae56d6358f3020349590d121a2f5a51fcf1f296644ce3e3f7f4ce542/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
