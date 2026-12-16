# Abadox: The Deadly Inner War (NES)

Abadox: The Deadly Inner War is a scrolling shooter released for the NES in North America in 1990. A rescue mission inside a planet-sized organism alternates between horizontal flight and plunges into its depths.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/abadox-the-deadly-inner-war --rom "/path/to/game.nes" --out /tmp/abadox-the-deadly-inner-war-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`2719fb04f979dcd72060adfc33592ab9ea4f05b1117d28d69eea9537294962e5`](2719fb04f979dcd72060adfc33592ab9ea4f05b1117d28d69eea9537294962e5/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
