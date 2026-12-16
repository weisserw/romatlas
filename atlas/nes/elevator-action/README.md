# Elevator Action (NES)

Elevator Action is an arcade action game released for the NES in North America in 1987. A spy descends a high-rise by lift and escalator, stopping at red doors to collect secret documents.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/elevator-action --rom "/path/to/game.nes" --out /tmp/elevator-action-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`b72c924bcaed17a7846695e8639e6621562e2668ee344e90edb853c50a2b576c`](b72c924bcaed17a7846695e8639e6621562e2668ee344e90edb853c50a2b576c/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
