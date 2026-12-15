# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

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
