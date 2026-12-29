# R2 · pass-002

Inputs [commentary](../../round2/commentary.md), [R1 bytes](../r1/windows.txt), [map](../../../maps/pass-002.json). Read-only analysis, 20G available, scratch 208K.

* SLOT. R1 found no AD 06 60 without a save or push. But the save at $81FA goes to the same $03F6 that $8486 immediately overwrites. Compare both dataflows through panel calls and search other RAM operands in accepted code for aligned LDA/JSR and an independent kill of A and flags. Distinguish dead stores, flags, shared entries and I/O from genuine redundant loads. If same-role redundant loads and the local parallel explain the exact fragment, propose Static. Stop if broad examples alone leave a plausible object alternative.
* MOVE and BOX. R1's reached RTS and timed EA run establish other uses only. Compare local exit conventions including repeat branches versus actually unreferenced terminators, and test physical padding versus software timing via layout and packet helper boundaries. Seek an independent signature for a return, prelude or spacer. Stop if the convention depends on entry or alignment assumptions contradicted locally.
* Assess other source uncertainties including support page five by inspecting the target itself separately from the X question. Reuse successful progression. Review rejection scope on the primary artifacts.
