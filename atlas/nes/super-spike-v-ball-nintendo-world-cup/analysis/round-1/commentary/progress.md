# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 • pass-001 • active

First byte-identical rebuild after audio, screens, team decisions and camera pass.
Reviewed PRG pairs starting at physical banks 0, 2, 6, 10 and 26, header and CHR,
subject to a final cross-check of symbols. Additional partial fixed-pair notes.
Remaining pairs 4, 8, 12, 14, 16, 18, 20, 22, 24, 28, 30 (review.json pending).
Edit notes/<even physical bank> and vocab then use apply1.py with all reviewed
pair numbers to update the local source, symbols and inventory. Hash checks
protect edits outside that format. index1.py gives a compressed view by pair
and optional CPU start/end. No lead IDs consumed or issued.
Pairs 4 and 8 added, byte-identical. Pending pairs 12,14,16,18,20,22,24,28,30.
Verified byte-identical through volleyball, header/CHR, pairs 16,18,26. Pending soccer pairs 20,22,24,28,30. Final symbol and reading copy checks remain.
Byte-identical with pairs 20,22,24. Remaining physical pairs 28 and 30 plus cross-check and fresh reading.
Pair 28 verified byte-identical. Remaining fixed 30/31 and final checks.

## Round 1 • pass-001 • commentary handoff

Completed the remaining fixed pair and cross-check across both games. All
1,517 code, 85 data, two image and one text regions reviewed, covering
488,391 of 524,304 bytes (93.15%). [Review](review.json) includes 2,406
unit records. The 305 unknown ranges have boundary or use notes and remain
unclassified (35,913 bytes). No classified ranges deferred. Final editorial
acceptance and whole-ROM classification remain separate.

The [assembly](source/game.asm) uses V and S for game contexts, shared
audio and hardware names, and local aliases where scratch, player arrays,
menu fields or display work overlap. Rechecked branch convergence and loop
names across pairs and corrected damaged prefixes. The two unresolved
direct operands remain numeric, with the corresponding physical questions
in [uncertainties](uncertainties.md). Data inspection used caller indexing,
word loads, neighboring boundaries, repeated layouts and the initial
[structural inspection](../analysis/pass-001-notes.md). Exact stream ends,
record subfields and displayed CHR subsets remain uncertain.

Representative checks in the refreshed [reading copy](reading-after.asm)
and source/game.asm respectively

* VParseSound 2469 / 444 and VExpandTiles 3910 / 1885. Follow command
  selection and stream advancement into their handlers.
* VPredictFlight 15400 / 13375. Follow fractional carry, gravity, descent
  thresholds, first-crossing times and the signed position products.
* SPasswordMenu 32054 / 30029. Check the four-byte stride, mismatch and
  termination paths, nonzero tens contributing ten and team overflow.
* SPlanFlight 43444 / 41419 and SDivideWide 44166 / 42141. Trace axis
  selection, duration bias, signed rates, endpoint correction, gravity
  and the trial subtraction with remainder restoration.
* SDrainTransferRing 45599 / 43574 and SSelectPair 52442 / 50417. Trace
  budgeted unrolled writes, scratch restoration, paired window selection
  and trailer mismatch into the interrupt router.

[Final verification](pass-001-verify.json) byte-identical SHA-256
dbd8f793bd841cf967d499f80fd042b7abd40f7a6567db479ff081ccb984af4c.
The reading copy was refreshed after verification. No lead IDs consumed
or issued. No toolkit issues found. At handoff 20 GiB free, scratch 204 KiB.

The local editing helpers index1.py and apply1.py, notes, vocab and role
lists depend on the frozen pass-001 ranges and operands. Preserve the
verified source as authoritative. Do not replay against a changed map.
