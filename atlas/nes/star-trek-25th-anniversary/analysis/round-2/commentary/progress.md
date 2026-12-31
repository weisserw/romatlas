# Round 2 commentary

Pass-002 map and state 80571c80 differ from 91b8ef45. Preserved all prior work under analysis/round-1/commentary. Preparation verified byte-identical. Review in progress. Compare instructions by physical offset and CPU view, move eleven alternate labels inside BIT skips, revisit prior dependencies and annotate all new regions.

Traced new lower scene callbacks and actor helpers, panel and inventory services, sound entries, combat movement and display. Staged commentary in scratch/c2notes for these banks. Fixed-bank handlers, remaining bridge callbacks, data and inventory integration in progress.

## Current-source handoff

The classification covers 524,296 bytes. All 70,283 code bytes and 454,013 classified non-code bytes are covered by this commentary pass. The eight single-byte exceptions remain unknown with local notes. See [uncertainties](uncertainties.md). There are no remaining readability ranges. This did not extend classification, establish natural reachability, exercise gameplay or perform final editorial acceptance.

The baseline, frozen state, current map and analysis state all match pass-002, SHA-256 starting 80571c80. Matched old instructions by physical location and checked their decoding in the new view. The 1,325 unchanged scaffold ranges retained valid review work, with affected dependencies revised. Eleven old instruction starts now lie within BIT operands. Their alternate symbols and comments describe both paths. Rechecked the wider set of alternate branches and dispatcher words, including four existing BIT skips entered by the high command directory. All 1,796 current entries and 2,305 units have reviewed status, physical boundaries and refreshed locations. The scaffold retains the execution views. A routine can have separate unit records in adjacent entries. Alternate paths overlap their parent instruction.

First integrated build 4b6f2042 verified byte-identically. Review of the expanded listing found obsolete gap notes at new BIT sites, numeric far calls into newly named combat and closing code, omitted dispatcher entry names, an incorrect instrument field order in the score description and unclear scratch aliases. Corrected these in source. Checked 56 variable-length scene descriptors through the exit fallback, and used r1a's consumer, pointer and endpoint checks for packing, track streams and image resources. Uncertain subdivisions within mixed script and drawing data remain described as such. The $60 exceptions have no supported control edge. The upper-window text continuation in bank eight is distinct from its lower scene view.

Final commentary.py verify passed byte-identically. [Verification](verification.json) records game.asm 6887f218 and symbols.inc dd56c92d, rebuilding the original SHA-256 62b471c69c2f18e5a20b5cbf51a77126c96986316781a790cff376ebf463a03c. Refreshed reading-after.asm with commentary.py read. The independently maintained source and its local assets are authoritative. Scratch editing aids are specific to this frozen comparison and must not overwrite later edits.

| game.asm lines | reading-after.asm lines | Reading check |
|---|---|---|
| 78, 39164 | 1229, 40315 | Arrival-specific palette selection uses alternate loads inside BIT. The scene directory selects local descriptors and copies all 25 initial colours. |
| 1040, 1181 | 2191, 2332 | Three five-byte steering candidates retain signed differences, magnitudes and an asymmetric score. The best point drives signed acceleration, speed limits and the proximity result. |
| 6008, 12888 | 7159, 14039 | The five-bit bridge alphabet is separate from the packed away dialogue and its bank-eight continuation. |
| 10234, 10450 | 11385, 11601 | Inventory queries populate visible IDs. Edge movement walks forward or backward through available items before redrawing the cursor. |
| 14749, 46629 | 15900, 47780 | Track headers and controls are annotated separately from DMC playback. The second sample also consumes the first byte of the signed direction table. |
| 15669, 19576, 19727 | 16820, 20727, 20878 | Backdrop columns advance by expanded byte count. Projectile positions use the high product byte along the shorter angular arcs and signal completion at phase 64. |
| 20594, 20696, 21010 | 21745, 21847, 22161 | The encounter initializes both status diagrams, updates once per timer expiry and dispatches a one-based action through the masked index. |
| 22423, 22617 | 23574, 23768 | Both rear shield paths mask a different pair from the one they write. The visible consequence is uncertain. |
| 39542, 42763 | 40693, 43914 | Screen conversion preserves fractional bits before clipping. A side probe restarts the class list per sample and includes the last point. |
| 43452, 44964, 45777 | 44603, 46115, 46928 | Actor commands select a handler word, align to another actor or dispatch a service through an alternate load and restore the lower bank. |

## Final editorial acceptance

[Editorial review](editorial-audit.md) after [r2a](../analysis/redirect/r2a/report.md). Reused the checks above and corrected eight button tests, including the specialist selection loop at game.asm 29703–29763. Clarified the shake and new drawing origin at 15211–15219 and the second nametable copy and CHR transfer at 31679–31715. All source locations preserved. No deferred readability ranges or new structural leads. Eight bytes remain unknown.

The final commentary.py [audit](audit.json) passed for 1,796 regions and 2,305 units. Fresh [verification](verification.json) of game.asm 3ffe75bd and symbols.inc dd56c92d matched the original byte for byte. Checked the refreshed reading-after.asm at 16362 and 32843–32864. This supersedes the source digest in the initial handoff.
