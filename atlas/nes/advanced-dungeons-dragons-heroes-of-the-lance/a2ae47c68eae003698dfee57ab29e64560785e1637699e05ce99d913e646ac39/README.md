# Advanced Dungeons & Dragons: Heroes of the Lance (NES)

Advanced Dungeons & Dragons: Heroes of the Lance is a side-scrolling role-playing game released for the NES in North America in 1991. A party of eight heroes ventures into the ruins of Xak Tsaroth. Switching the lead character changes the abilities available in combat.

This directory contains the reverse-engineered metadata needed to reconstruct a complete, annotated 6502 assembly source code listing for Advanced Dungeons & Dragons: Heroes of the Lance.

## Generating the source code

You will need your own copy of the original NES ROM image. **This repository does not contain ROMs or extracted game assets.**

Run this command and compare the SHA-256 fingerprint of the entire file with the directory name.

```sh
sha256sum "/path/to/game.nes"
```

```text
a2ae47c68eae003698dfee57ab29e64560785e1637699e05ce99d913e646ac39
```

If the fingerprints match, [install and build ROMAtlas](../../../../README.md#setup). From the repository root, run the following command with your ROM path and a new output directory outside the repository.

```sh
python3 scripts/archive.py restore \
  atlas/nes/advanced-dungeons-dragons-heroes-of-the-lance/a2ae47c68eae003698dfee57ab29e64560785e1637699e05ce99d913e646ac39 \
  --rom "/path/to/game.nes" \
  --out /tmp/advanced-dungeons-dragons-heroes-of-the-lance-restored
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

[ROM fingerprint for Advanced Dungeons & Dragons: Heroes of the Lance](../README.md) · [Browse all NES games](../../README.md) · [Browse all platforms](../../../README.md) · [ROMAtlas home](../../../../README.md)
