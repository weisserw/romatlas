# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass-001

* D1-E64E remains the only structural gap. File $665E in PRG3 maps to CPU $E64E under [0,1,2,3]. See [PackControl and RecordRest](source/game.asm#L10375) and [WriteControl](source/game.asm#L10475). The transfer at $E64B jumps to $E6F1. Both control paths there return at $E714, so neither consumes $E64E. The JSR at $E625 targets $E64F. The byte resembles an extra return. For redirect compare other driver tail jumps and return stubs, including the zero-displacement branch into the return at $E6F0. Check whether any independent entry contract or source pattern discriminates a spare exit from a literal. No new execution claim.
* The directory starts arithmetically at $E84D, three bytes before the first positive cue. The volume sequence from $E843 also reads plausibly through the terminator at $E84F. Entry zero, stream sharing and exact DMC endpoints are unresolved. The repeat command tests A, which can hold different bytes on first and later visits. No assumption about the composer's intended loop syntax.
* Scene actor identities and individual tile illustrations remain open. Names describe motion, queue format and timing. AI strategy names describe the hand tests and simulated removals, without a claim of optimal play. ScoreLock names the check only. No writer or condition for enabling it is assumed.
