# Dr. Chaos (NES)

Dr. Chaos is a horror adventure released for the NES in North America in 1988. Side-view exploration of a mansion gives way to first-person searches of individual rooms for hidden entrances.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/dr-chaos --rom "/path/to/game.nes" --out /tmp/dr-chaos-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`460ef8ae5446809fceaf90304b0949530c111d16ece24f301b8bc877babac6df`](460ef8ae5446809fceaf90304b0949530c111d16ece24f301b8bc877babac6df/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
