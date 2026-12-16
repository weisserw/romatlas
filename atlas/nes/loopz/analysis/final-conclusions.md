# Loopz for NES · pass-003

The [current map](../maps/current.json) covers all 131,088 physical bytes, including the 16-byte header. It preserves 299 evidence-backed regions from pass-002. These account for 14,590 code bytes and 116,497 non-code bytes. The sole additional byte brings non-code coverage to 116,498. Of the code bytes, 4,549 have Observed provenance and 10,041 have Static provenance. The [scenario record](scenarios.json) distinguishes ordinary play from artificial visits, including the last puzzle, congratulations screen and credits.

## User-authorized manual fallback

The user explicitly authorized generic Data of unknown meaning for the listed residual bytes in this batch only, provided at most ten remained. Before annotation the internal state, current export and pass-002 agreed. The exact complement was the single half-open file range [72017, 72018), hex [$11951, $11952), length 1. Region 307 records Manual provenance with no execution view. Its value remains $EA.

In PRG bank 8 with CPU slots [8, 9, 14, 15], the byte maps to $9941. The shared sound stream consumes $FF at $9940 and redirects to a list. The score wrapper calls $9942 directly. These facts establish the neighboring boundaries. Both padding and a leading NOP remain possible. The [R1-EA review](redirect/r002-boundary/results.md) found no independent reader, entry or repeating separator convention. The user's instruction resolves only how to represent this byte in the map. Its actual role is unproven.

The [disassembly handoff](handoff-disassembly-003.md) records a byte-identical checkpoint. The map SHA-256 is 779538f814f9b688a709c773ae7d64dfc9d06e94f59e6bce7194920e25615158. The original and rebuilt image SHA-256 is 4ba0e34844b780a354b53495205832565402b6e9a9be6e6564d6e5191ba93ab2.

## Final review

The [commentary handoff](handoff-commentary-003.md) and [redirect closure](handoff-redirect-003.md) account for the sole map change. No ready leads remain. The [editorial audit](../commentary/audit.json) passed for 300 regions and 410 unit records. The [verification](../commentary/verification.json) matched every input byte. The [review notes](../commentary/progress.md) and [remaining uncertainties](../commentary/uncertainties.md) distinguish source readability from evidence of execution or intended meaning.
