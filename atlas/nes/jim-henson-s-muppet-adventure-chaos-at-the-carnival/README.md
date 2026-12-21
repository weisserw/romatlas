# Muppet Adventure: Chaos at the Carnival (NES)

Muppet Adventure: Chaos at the Carnival is a 1990 US NES action game in which four carnival rides, a river ride, a car ride, a space shooter and a maze, can be played in any order, each with its own controls and goal of winning a key. Collecting all four keys opens the Grumpasaurus Cave, where the Grumpasaurus and Dr. Grump wait as the final bosses.

This directory contains the reverse-engineered metadata needed to reconstruct a complete, annotated 6502 assembly source code listing for Muppet Adventure: Chaos at the Carnival.

## Generating the source code

Supply your own iNES or NES 2.0 file for the same game revision. ROMAtlas accepts different headers when the remaining bytes and cartridge layout match. **This repository does not contain ROMs or extracted game assets.**

First, [install and build ROMAtlas](../../../README.md#setup). Run this command from the repository root with a new output directory outside the repository.

```sh
python3 scripts/archive.py restore \
  atlas/nes/jim-henson-s-muppet-adventure-chaos-at-the-carnival \
  --rom "/path/to/game.nes" \
  --out /tmp/jim-henson-s-muppet-adventure-chaos-at-the-carnival-restored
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
