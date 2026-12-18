# Commentary progress

## Archive repair (after round 3)
- Quoted ROM texts became slices of image.nes so that the archive script accepts the source. Names, comments, line numbers and bytes are the same; see archive-repair.md.
- After an edit of the notes, run in this order: build.py --write, review.py --write (it expects the quoted form), romtext.py --write, then the toolkit's verify and read.

## Round 3: complete for the current source (map checkpoint pass-004)
- Carry-over: the pass-003 commentary is kept in analysis/round-2/commentary/, its notes in analysis/round-2/commentary-notes/, with checksums in analysis/round-2/commentary.sha256. The new baseline was made with commentary.py prepare. 1105 of 1106 entries match by id, offset, length and kind and kept their review; region 1106 replaces the old gap entry, so the count is still 1106.
- Region 1106 (bank 7 $C24C-$C24E) is data by the user-authorized fallback, meaning unknown. Source, review and uncertainties.md say so.
- Scope: 1106 of 1106 entries and 282 code units reviewed, no deferred ranges. What was reread and fixed: editorial-audit.md.
- Verification: commentary.py audit and verify pass, rebuild byte-identical (audit.json, verification.json). reading-after.asm is current.

## Round 2: complete at that time (map checkpoint pass-003)
- Carry-over: the pass-002 commentary is kept whole in analysis/round-1/commentary/, its notes in analysis/round-1/commentary-notes/, with checksums in analysis/round-1/commentary.sha256. The scaffold is the same, 1106 entries, so all names, comments and review credit carried over; the rebuilt source was identical before any edit.
- The 18 regions whose map label or evidence changed in pass-003 were rechecked by hand. Names already matched; only the blank sprite needed a note that its slot byte $3F is not used.
- Final editorial audit: done, see editorial-audit.md for what was read, fixed and accepted. 44 review summaries changed, plus branch comments and symbols.
- Scope: 1106 of 1106 entries and 282 code units reviewed. No deferred ranges in classified source. File 115292-115294 (bank 7 $C24C-$C24E) was an unknown gap at that checkpoint; see round 3.
- Verification: commentary.py audit and verify pass, rebuild byte-identical (audit.json, verification.json). reading-after.asm was refreshed.

## Files
- source/ is the maintained assembly, produced by `analysis/tools/commentary/build.py --write` from the hand-written notes beside that script. To change a name or comment, edit the notes, rerun build.py, then `review.py --write`, then the toolkit's verify and read. build.py overwrites direct edits of source/.

## Round 1
- Wrote all names, comments and the 480 quiz subject notes on pass-002. Its progress record is analysis/round-1/commentary/progress.md.
