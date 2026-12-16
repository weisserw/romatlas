# Lode Runner (NES)

Lode Runner is a puzzle platformer released for the NES in the United States in 1987. As you collect gold, you can dig temporary holes in brick floors to trap guards or open a route to a lower platform.

This directory contains the reverse-engineered metadata needed to reconstruct a complete, annotated 6502 assembly source code listing for Lode Runner.

## Generating the source code

Supply your own iNES or NES 2.0 file for the same game revision. ROMAtlas accepts different headers when the remaining bytes and cartridge layout match. **This repository does not contain ROMs or extracted game assets.**

First, [install and build ROMAtlas](../../../../README.md#setup). Run this command from the repository root with a new output directory outside the repository.

```sh
python3 scripts/archive.py restore \
  atlas/nes/lode-runner \
  --rom "/path/to/game.nes" \
  --out /tmp/lode-runner-restored
```

ROMAtlas verifies the archived source, then checks that the assembly reproduces your file byte for byte, including your header. The original file stays untouched. Maps and hardware notes describe the archived configuration.

The archived file’s SHA-256 is `fab50c2e96710ca620710e719c72bbd2ef71cd854f8b2ae1348314bc10d421d9`. Your full-file hash can differ.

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

[ROM fingerprint for Lode Runner](../README.md) · [Browse all NES games](../../README.md) · [Browse all platforms](../../../README.md) · [ROMAtlas home](../../../../README.md)
