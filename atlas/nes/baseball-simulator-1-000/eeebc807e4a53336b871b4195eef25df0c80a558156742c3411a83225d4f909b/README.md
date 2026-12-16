# Baseball Simulator 1.000 (NES)

Baseball Simulator 1.000 is a baseball game released for the NES in North America in 1990. Alongside conventional league play, the Ultra League features pitches and hits that defy the laws of physics.

This directory contains the reverse-engineered metadata needed to reconstruct a complete, annotated 6502 assembly source code listing for Baseball Simulator 1.000.

## Generating the source code

Supply your own iNES or NES 2.0 file for the same game revision. ROMAtlas accepts different headers when the remaining bytes and cartridge layout match. **This repository does not contain ROMs or extracted game assets.**

First, [install and build ROMAtlas](../../../../README.md#setup). Run this command from the repository root with a new output directory outside the repository.

```sh
python3 scripts/archive.py restore \
  atlas/nes/baseball-simulator-1-000 \
  --rom "/path/to/game.nes" \
  --out /tmp/baseball-simulator-1-000-restored
```

ROMAtlas verifies the archived source, then checks that the assembly reproduces your file byte for byte, including your header. The original file stays untouched. Maps and hardware notes describe the archived configuration.

The archived file’s SHA-256 is `eeebc807e4a53336b871b4195eef25df0c80a558156742c3411a83225d4f909b`. Your full-file hash can differ.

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

[ROM fingerprint for Baseball Simulator 1.000](../README.md) · [Browse all NES games](../../README.md) · [Browse all platforms](../../../README.md) · [ROMAtlas home](../../../../README.md)
