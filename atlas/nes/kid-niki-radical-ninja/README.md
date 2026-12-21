# Kid Niki: Radical Ninja (NES)

Kid Niki: Radical Ninja is a side-scrolling action platformer released for the NES in the United States in 1987. Niki can jump with his sword spinning to strike flying enemies, but a boss can knock the blade out of his hands.

This directory contains the reverse-engineered metadata needed to reconstruct a complete, annotated 6502 assembly source code listing for Kid Niki: Radical Ninja.

## Generating the source code

Supply your own iNES or NES 2.0 file for the same game revision. ROMAtlas accepts different headers when the remaining bytes and cartridge layout match. **This repository does not contain ROMs or extracted game assets.**

First, [install and build ROMAtlas](../../../README.md#setup). Run this command from the repository root with a new output directory outside the repository.

```sh
python3 scripts/archive.py restore \
  atlas/nes/kid-niki-radical-ninja \
  --rom "/path/to/game.nes" \
  --out /tmp/kid-niki-radical-ninja-restored
```

ROMAtlas verifies the archived source, then checks that the assembly reproduces your file byte for byte, including your header. The original file stays untouched. Maps and hardware notes describe the archived configuration.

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

[Browse all NES games](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
