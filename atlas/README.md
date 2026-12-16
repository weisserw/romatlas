# ROMAtlas disassembly archive

## Browse by platform

- **[NES · Total NES Disassembly](nes/README.md)** — Browse the alphabetical game index and restore guides for our effort to reverse engineer every US NES release.
- [Game Boy and Game Boy Color](gb/)
- [Game Gear](gg/)
- [Master System](sms/)
- [Super NES](snes/)

## Generate the source code

[Build ROMAtlas](../README.md#setup). For NES, select a game and run its restore command with your own iNES or NES 2.0 file. Compatible headers can differ.

For other platforms, run `sha256sum "/path/to/game.rom"` on your own ROM image. Look for the directory matching the full fingerprint.

NES archives live in `nes/<game>/`, with distinct names for different revisions.
Other platforms use `<platform>/<game>/<full-rom-sha256>/`. Each archive
contains final maps, editorial reconstruction metadata, review records and agent
documents. Original ROMs, generated assembly, extracted assets, scratch evidence
and toolkit-issue reports are excluded.

For example, to restore Alleyway, run this command from the repository root with your ROM path and a new output directory outside the repository.

```sh
python3 scripts/archive.py restore atlas/gb/alleyway/ed8070e011713527bdc03e2b9cec9f9c4a7e3aaa00e57e8786a186b265da1bb2 --rom /path/to/alleyway.gb --out /tmp/alleyway-restored
```

Open `reading-after.asm` to read the annotated listing or `source/` to explore the buildable source tree. The restore command checks that the rebuilt ROM matches your original byte for byte.

## Creating an archive

Create or replace a result using `python3 scripts/archive.py archive WORKSPACE`.
See [INSTRUCTIONS.md](../INSTRUCTIONS.md) for the complete workflow and pinned tools.
The Alleyway result has a completed editorial review and a byte-identical rebuild;
its phase-one records preserve a 31-byte unknown interval separately.
