# Dungeon Magic: Sword of the Elements (NES)

Dungeon Magic: Sword of the Elements is a first-person role-playing game released for the NES in North America in 1990. Players explore towns and dungeons and combine magical symbols to discover new spells.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/dungeon-magic-sword-of-the-elements --rom "/path/to/game.nes" --out /tmp/dungeon-magic-sword-of-the-elements-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`8967fc60472b051fbf726db04ddf1beb80e178d1f756cded5a5cfb598948ab37`](8967fc60472b051fbf726db04ddf1beb80e178d1f756cded5a5cfb598948ab37/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
