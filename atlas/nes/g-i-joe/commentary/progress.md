# Commentary progress

Round 3, baseline pass-003 (2,896 regions, sha256 55f45999). COMPLETE except editorial_audit, which stays pending for the final acceptance step.

1. The interrupted worker's edits in annot/ and analysis/tools were compared with round 2 and kept. A fresh mksource.py run gave the same source.
2. Required corrections of both handoffs checked in the generated source; the missing note on SoundSection_01D4 added.
3. Long runs: all 577 stretches of 20 or more instructions without a comment were read against the code. 771 block notes added, 198 stretches remain.
4. Wrong statements found and corrected: see analysis/handoff-round3-commentary.md.
5. uncertainties.md updated. review.json filled by mkreview.py: 2,896 regions and 2,965 units reviewed, 0 pending.
6. commentary.py verify after the last source edit: byte-identical. Reading copy refreshed.

## Reading pass, part A (2026-12-15)

1. All corrections of analysis/handoff-round3-redirect.md applied, for every bank and RAM $C2. The items settled by the r3-a runs are closed in uncertainties.md.
2. Every routine of banks 6, 7 and 8 read in full (27, 60, 83); 6, 10 and 12 had a wrong statement. Log: analysis/reading-pass.md.
3. Source rebuilt and verified byte-identical, review.json and reading copy refreshed. editorial_audit stays pending. Banks 9-11 follow in part B.

## Reading pass, part B (2026-12-15)

1. Every routine of banks 9, 10 and 11 read in full (78, 85, 6); 13, 9 and 2 had a wrong statement. Log: analysis/reading-pass.md.
2. Data notes of banks 6 to 11 compared with their bytes and readers. One more wrong routine in bank 8 (BuzzBoar_Update).
3. Source rebuilt and verified byte-identical, review.json and reading copy refreshed. editorial_audit stays pending. Banks 12-15 are not read in this pass yet.

## Reading pass, part C (2026-12-15)

1. Every routine of banks 12 and 13 read in full (70, 75); 13 and 12 had a wrong statement, and three data headers of bank 12. Log: analysis/reading-pass.md.
2. The raster band of stage 10 is the platform of the lift, not a status bar; names changed in banks 5, 12, 15 and RAM $0722/$0723.
3. Source rebuilt and verified byte-identical, review.json and reading copy refreshed. editorial_audit stays pending. Banks 14 and 15 are not read in this pass yet.

## Reading pass, part D (2026-12-15)

1. Every routine of banks 14 and 15 (142, 134) and all 24 RAM overlays read in full; 12, 28 and 3 had a wrong statement. Most of those in bank 15 are raster line numbers. The pass is complete: 760 routines, 118 with a wrong statement. Log: analysis/reading-pass.md.
2. Data notes of both banks and the overlays, and the remaining ones of banks 0-5, chr.txt and ram.txt, compared with bytes and readers.
3. Source rebuilt and verified byte-identical, review.json and reading copy refreshed. editorial_audit stays pending.

How to continue: edit commentary/annot/*.txt, never source/. Order of steps: annot/README.

## Final acceptance (2026-12-15)

The six corrections of the second sample, the mode 6 line count and a note on mode 19 were applied. Source rebuilt, verified byte-identical, editorial audit done: commentary/editorial-audit.md. This replaces the remarks above that editorial_audit is pending.
