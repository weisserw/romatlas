# M.U.L.E. (NES)

M.U.L.E. is an economic strategy game released for the NES in the United States in 1990. Colonists outfit robotic mules to work their land, then trade food, energy and Smithore in live auctions.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/m-u-l-e --rom "/path/to/game.nes" --out /tmp/m-u-l-e-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`b924c76d441634c3cb31cdc6577ed62197a10e04b446a21118faf7ffe6d0ce18`](b924c76d441634c3cb31cdc6577ed62197a10e04b446a21118faf7ffe6d0ce18/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
