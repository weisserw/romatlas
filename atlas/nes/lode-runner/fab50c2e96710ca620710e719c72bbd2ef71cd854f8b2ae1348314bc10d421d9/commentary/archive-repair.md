# Lode Runner archive repair

The archive recipe could not reference the quoted menu text in the generated baseline. The same spelling occurred in three text tables. In game.asm, 23 records now express the tile values as hexadecimal bytes with a short description of each row. Addresses, spacing tiles, terminators, labels and source line numbers are unchanged. The original annotated file and prior verification records are saved locally in analysis/archive-repair-backups/.

I checked the title, status and editor records against the input at physical offsets $1D96–$1E3C, $1E43–$1EAE and $2864–$2878 inclusive. All 296 bytes matched. The strict commentary audit covered 58 regions and 348 units and rebuilt all 24,592 bytes identically. The revised game.asm SHA-256 is c21d0ae6f6f505faa32988eeaf44a7518a701283504bd7b56b22d98e9aaf387c.

The numeric records require tile decoding to read exact screen typography. No review credit, classification or gameplay conclusions changed. The limitations in uncertainties.md still apply.

The disposable archive probe restored the annotated source exactly and verified a byte-identical rebuild with complete editorial status. The probe CLI takes document selections separately from the public game profile, which remains in archive-options.json for the publishing runner.
