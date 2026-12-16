# Destination Earthstar (NES)

Destination Earthstar is a space combat game released for the NES in North America in 1990. Players navigate between planets from a cockpit view and switch to side-scrolling flight near the surface.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/destination-earthstar --rom "/path/to/game.nes" --out /tmp/destination-earthstar-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`4728808a5afc3bff8b4bbef8db946e04e95cdf89b225a2fe1e2a9006a9152f10`](4728808a5afc3bff8b4bbef8db946e04e95cdf89b225a2fe1e2a9006a9152f10/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
