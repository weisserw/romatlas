# Cabal (NES)

Cabal is an arcade shooter released for the NES in North America in 1990. Players move across the foreground and roll behind cover while aiming a cursor at a destructible battlefield.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/cabal --rom "/path/to/game.nes" --out /tmp/cabal-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`0d45759cb5375a3e799a5da6b9a4f3431501350b524901b4f987a48bc2280659`](0d45759cb5375a3e799a5da6b9a4f3431501350b524901b4f987a48bc2280659/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
