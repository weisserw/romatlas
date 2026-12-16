# Ghoul School (NES)

Ghoul School is a horror adventure released for the NES in North America in 1992. A student searches a monster-infested high school, finding new uses for everyday objects from classrooms and the gym.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/ghoul-school --rom "/path/to/game.nes" --out /tmp/ghoul-school-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`3a97304139811404f0358fb2fbb904b252658630f56cf32753ddbbcca264b2fb`](3a97304139811404f0358fb2fbb904b252658630f56cf32753ddbbcca264b2fb/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
