# Caesars Palace (NES)

Caesars Palace is a casino simulation released for the NES in North America in 1992. Players walk the casino floor to choose among table games, slot machines and other ways to spend their virtual bankroll.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/caesars-palace --rom "/path/to/game.nes" --out /tmp/caesars-palace-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`153068655b6074769cb1b4ce02ac063b996c63b9641caf9f26f5be8041538576`](153068655b6074769cb1b4ce02ac063b996c63b9641caf9f26f5be8041538576/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
