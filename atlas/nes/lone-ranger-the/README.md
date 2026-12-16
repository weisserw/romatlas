# The Lone Ranger (NES)

The Lone Ranger is a Western action-adventure game released for the NES in the United States in 1991. Players explore towns from above, chase outlaws through side-scrolling stages and switch to a first-person view for shootouts.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/lone-ranger-the --rom "/path/to/game.nes" --out /tmp/lone-ranger-the-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`ea2e095bf09f5cdbc54559c2dd524da4f0470937e45537fb82716324e6c832ca`](ea2e095bf09f5cdbc54559c2dd524da4f0470937e45537fb82716324e6c832ca/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
