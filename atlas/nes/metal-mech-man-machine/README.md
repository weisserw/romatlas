# Metal Mech: Man & Machine (NES)

Metal Mech: Man & Machine is a side-scrolling shooter released for the NES in the United States in 1991. Tony can eject from his mech and explore narrow passages on foot.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/metal-mech-man-machine --rom "/path/to/game.nes" --out /tmp/metal-mech-man-machine-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`9db15452c34c20267dc1b74e5c37fa22868922f92dc7886e28da278ec373bf8e`](9db15452c34c20267dc1b74e5c37fa22868922f92dc7886e28da278ec373bf8e/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
