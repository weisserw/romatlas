# M.U.S.C.L.E.: Tag Team Match (NES)

Bandai released M.U.S.C.L.E.: Tag Team Match for the NES in the United States in 1986. In this wrestling game, players pick two wrestlers from a roster of eight and fight in rings with hazards such as ice and electrified ropes.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/m-u-s-c-l-e --rom "/path/to/game.nes" --out /tmp/m-u-s-c-l-e-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`b971b9c5d052dd53d1dca73370c36c4247050ed18a1d7ffb41c3bd047f3107f7`](b971b9c5d052dd53d1dca73370c36c4247050ed18a1d7ffb41c3bd047f3107f7/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
