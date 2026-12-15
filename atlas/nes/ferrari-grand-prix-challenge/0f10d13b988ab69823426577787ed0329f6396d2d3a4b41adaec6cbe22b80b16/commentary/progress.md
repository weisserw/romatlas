# Commentary progress

Prepared verified baseline (pass-004, round 4).  Earlier rounds are kept below; the round-3
copy of this file is in analysis/round-3/commentary/progress.md.

## Round 3 commentary (2026-12-14), baseline pass-003

Preservation: the complete round-2 commentary/ was copied to analysis/round-2/commentary/
(verified identical with diff -r, README added) before `commentary.py prepare` made a fresh
baseline from pass-003 (maps/current.json = analysis/state.json = maps/pass-003.json, sha256
80af6b78...).  The moved original is kept at scratch/commentary-round2-moved/ (not deleted).

Carry-over: notes/, tools/*.py and uncertainties.md copied from round 2.  Map diff
pass-002 -> pass-003: two new 1-byte Code regions (98469, 114853), seven regions
Static -> Observed and evidence text changed on nine partly fetched regions; no boundary
moved, so every name/comment landed on the same bytes (tools/check_notes.py: no orphaned key).

Edits: new notes/07-round3.txt (block comments for ResetStubCopy16k_6_OldRts and
ColdStartNop, revised note for the bank-12 filler at $8096); unknown-byte note and review
summary now cite L-019 and explain the orphan-RTS/padding ambiguity; HEADER updated to
pass-003 / 1 unknown byte; State19 comment notes the r2-a session run; uncertainties.md
revised (screen observation wording, Round 3 section).  Provenance of the upgraded regions is
shown by the generated region headers; no prose claimed them unobserved.

Scope: all 524 code regions (30,713 bytes), 332 data regions, 32 CHR units and 1 unknown
byte.  review.json: 889 entries reviewed with summaries/source, 874 units.  editorial_audit
stays pending.

Verification: `commentary.py verify` ok, byte_identical true; reading copy refreshed with
`commentary.py read`.

## Round 3 final acceptance (2026-12-14)

Editorial audit using targeted checks only; the 889 entry reviews were reused.

New notes/08-final-labels.txt:
- 129 D/E table labels for indexed reads. E means the name is a header equate because the table
  sits inside a routine.
- O overrides that keep fixed-bank $8000-$BFFF reads raw.
- ClearRam page bases.
- `SndFxVar_07BE-$7C,x`.

Other changes:
- Local tool annotate.py:
  - E directive and header equates.
  - keeps the generated region note when a data label starts the region.
  - PRG_BANK1_SCENERY.
  - data-unit source lines now point at the label.
- Notes: symbols replace stale raw addresses; certainty wording fixed. HEADER: corrected bank
  list and naming convention.

Results:
- review.json: 889 entries reviewed, 1003 units, editorial_audit reviewed.
- `commentary.py audit`: ok, byte_identical true; reading copy refreshed.

Details are in editorial-audit.md.

## Round 4 commentary and final acceptance (2026-12-14), baseline pass-004

Preservation: the complete round-3 commentary/ was copied to analysis/round-3/commentary/
(verified identical with diff -r, README added).  The working copy was moved to
scratch/commentary-round3-moved/ (not deleted), and then `commentary.py prepare` made a fresh
baseline from pass-004 (maps/current.json = analysis/state.json = maps/pass-004.json, sha256
4442f1d2...; 889 entries, byte_identical true).

Carry-over: notes/, tools/*.py, uncertainties.md and editorial-audit.md were copied from round 3.
The map diff from pass-003 to pass-004 adds one region: phys 100076, 1 byte, Data, Manual,
UserFallbackData_b12_86DC (the user-directed fallback for L-019).  No other region changed.
tools/check_notes.py reports no orphaned key.

Edits:
- New notes/09-round4.txt: a note on the Manual fallback byte.  It says the meaning is
  unknown, that the byte may be a vestigial RTS or padding, and gives no invented role.
- HEADER classification sentence.
- Builder unknown-note and summary text made generic.
- region_note case for the Manual fallback.
- SndNotePeriod "unclassified" fixed.
- uncertainties.md: Round 4 section.
- editorial-audit.md: Round 4 section, with round 3 kept as history.

Results:
- review.json: 889/889 entries reviewed, 1004 units, editorial_audit reviewed.
- `commentary.py verify` and `commentary.py audit`: ok, byte_identical true.  The reading copy
  was refreshed.
