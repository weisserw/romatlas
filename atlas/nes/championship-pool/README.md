# Championship Pool (NES)

Championship Pool is a billiards simulation released for the NES in North America in 1993. An overhead table and aiming guides help players plan shots in tournament, challenge and practice modes.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/championship-pool --rom "/path/to/game.nes" --out /tmp/championship-pool-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`2707303df6c360f64c8e56a558e32ca074c5148bfba6964799f8eb8811ae1c3e`](2707303df6c360f64c8e56a558e32ca074c5148bfba6964799f8eb8811ae1c3e/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
