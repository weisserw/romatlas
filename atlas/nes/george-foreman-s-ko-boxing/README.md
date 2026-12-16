# George Foreman's KO Boxing (NES)

George Foreman's KO Boxing is a boxing game released for the NES in North America in 1992. Players face a succession of heavyweight opponents, watching for openings to land punches and dodging counterattacks.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/george-foreman-s-ko-boxing --rom "/path/to/game.nes" --out /tmp/george-foreman-s-ko-boxing-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`9c65a6720c887ebe094a1f5e25a2041800d7c36c95365fe63c3f18c27530a10b`](9c65a6720c887ebe094a1f5e25a2041800d7c36c95365fe63c3f18c27530a10b/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
