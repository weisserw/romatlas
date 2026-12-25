# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

The selector calls in StartDarkSwatches, StartMidSwatches and StartLightSwatches use byte offsets 0, 2 and 4. ColorScreenPointers also supplies SpareSwatchPalette, a complete 32-byte palette transfer at physical $16F2. The next screen calls DrawGrid. No fourth selection is evident.

The alternate queue writers, delay loops, timer sweep, retry readers, layer helpers, zero-page scrub and mute path have mechanical descriptions. Static instruction checks and the sampled route establish no natural calls to several of these entries. SoundStateA, SoundStateB and SoundStateC have only clear operations in this listing. The reason PlayTestSound writes the high two port bits is unclear. No fault injection was attempted. The video sweep primes the PPU read buffer outside CompareVideoPattern and reads once per iteration.
