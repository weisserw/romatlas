# The Adventures of Rocky and Bullwinkle and Friends (NES)

The Adventures of Rocky and Bullwinkle and Friends is a platformer released for the NES in North America in 1992. Players switch between Rocky and Bullwinkle to use Rocky’s gliding ability and Bullwinkle’s antler charge.

This directory contains the reverse-engineered metadata needed to reconstruct a complete, annotated 6502 assembly source code listing for The Adventures of Rocky and Bullwinkle and Friends.

## Generating the source code

You will need your own copy of the original NES ROM image. **This repository does not contain ROMs or extracted game assets.**

Run this command and compare the SHA-256 fingerprint of the entire file with the directory name.

```sh
sha256sum "/path/to/game.nes"
```

```text
a9161a07bc6892153bca47c91f79e0312ae5679e19e41a1abd0dca11a769fc1d
```

If the fingerprints match, [install and build ROMAtlas](../../../../README.md#setup). From the repository root, run the following command with your ROM path and a new output directory outside the repository.

```sh
python3 scripts/archive.py restore \
  atlas/nes/adventures-of-rocky-and-bullwinkle-and-friends-the/a9161a07bc6892153bca47c91f79e0312ae5679e19e41a1abd0dca11a769fc1d \
  --rom "/path/to/game.nes" \
  --out /tmp/adventures-of-rocky-and-bullwinkle-and-friends-the-restored
```

ROMAtlas reconstructs the assembly source and checks that it assembles into a byte-for-byte identical copy of your ROM.

- **`reading-after.asm`** is a single annotated listing for reading and searching.
- **`source/`** contains the buildable assembly source tree and reconstructed game assets.

## What's in this directory?

| File or directory | Contents |
|---|---|
| [maps/](maps/) | Memory maps identifying code and data in the ROM. |
| [editorial.json](editorial.json) | Symbol names, comments and other edits used to reconstruct the annotated source. |
| [analysis/](analysis/) | Gameplay research, investigation notes and reverse-engineering findings. |
| [commentary/](commentary/) | Review records, verification results and remaining questions. |
| [archive.json](archive.json) | ROM identity, review status and file checksums. |

Some routines and data structures may still be only partially understood. See the [remaining uncertainties](commentary/uncertainties.md) for details.

## Total NES Disassembly

This game is part of [ROMAtlas's Total NES Disassembly initiative](../../README.md), an effort to reverse engineer every NES game released in the United States.

[ROM fingerprint for The Adventures of Rocky and Bullwinkle and Friends](../README.md) · [Browse all NES games](../../README.md) · [Browse all platforms](../../../README.md) · [ROMAtlas home](../../../../README.md)
