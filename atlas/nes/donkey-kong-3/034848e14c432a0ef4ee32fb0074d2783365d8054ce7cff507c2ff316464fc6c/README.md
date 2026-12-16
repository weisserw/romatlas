# Donkey Kong 3 (NES)

Donkey Kong 3 is an arcade shooter released for the NES in North America in 1986. Stanley the gardener uses insect repellent to drive Donkey Kong up a pair of vines while keeping swarms of insects away from his flowers.

This directory contains the reverse-engineered metadata needed to reconstruct a complete, annotated 6502 assembly source code listing for Donkey Kong 3.

## Generating the source code

Supply your own iNES or NES 2.0 file for the same game revision. ROMAtlas accepts different headers when the remaining bytes and cartridge layout match. **This repository does not contain ROMs or extracted game assets.**

First, [install and build ROMAtlas](../../../../README.md#setup). Run this command from the repository root with a new output directory outside the repository.

```sh
python3 scripts/archive.py restore \
  atlas/nes/donkey-kong-3 \
  --rom "/path/to/game.nes" \
  --out /tmp/donkey-kong-3-restored
```

ROMAtlas verifies the archived source, then checks that the assembly reproduces your file byte for byte, including your header. The original file stays untouched. Maps and hardware notes describe the archived configuration.

The archived file’s SHA-256 is `034848e14c432a0ef4ee32fb0074d2783365d8054ce7cff507c2ff316464fc6c`. Your full-file hash can differ.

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

[ROM fingerprint for Donkey Kong 3](../README.md) · [Browse all NES games](../../README.md) · [Browse all platforms](../../../README.md) · [ROMAtlas home](../../../../README.md)
