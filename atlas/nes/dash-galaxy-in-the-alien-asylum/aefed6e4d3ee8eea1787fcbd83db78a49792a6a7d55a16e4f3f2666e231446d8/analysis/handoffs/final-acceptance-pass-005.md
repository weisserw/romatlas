# Final acceptance - editorial audit (checkpoint pass-005)

Status: **editorial_audit reviewed; `commentary.py audit` passed (ok, byte_identical true,
editorial_audit true).**  ROM classification: 65552/65552 bytes, of which 2 bytes are the
user-authorized **Manual fallback**.  **Evidence-backed classification: 65550/65552.**

## Manual fallback (separate from proven classification)
- Physical 7171-7172 (PRG0 CPU $9bf3-$9bf4, region 590, label ResidualBytes_9BF3) is generic Data
  with **unknown meaning**.  It is marked only by the batch-only user-authorized Manual fallback
  (confidence 0.0; see the "Manual fallback" section in analysis/progress.md).  It is not
  evidence-backed and not observed, and code (duplicate returns) vs orphan leftover is unresolved.
  The L-001 negatives still stand.

## Checks (targeted; pass-004 audit and round 1-5 review credit reused; no whole-source reread)
- Raw-address operands: only the 2 commented Reset RAM-clear operands.
- Map-label vs source-name: the same 13 renamed-table labels, all cross-referenced.
  ResidualBytes_9BF3 is identical in the map and the source.
- Comment identifiers vs defined symbols: no undefined @locals.  The CamelCase leftovers are the
  accepted Lo/Hi shorthand, op short names and map cross-references.
- Unused constants: only the JOYIDX_* enumeration, kept as before.
- Consistent symbols: no duplicate labels or address-sharing equates.  Hex-suffixed names are
  deliberate and headered.
- Stale wording in commentary/ about $9bf3-$9bf4 being unknown or classification being incomplete.
- Tentative names vs uncertainties.md: all defined and hedged.
- Naming/comment gaps: 498 globals, 672 locals, 0 unnamed jsr targets.

## Fixes
- tools/cmt/ann/02_core.txt: ResidualBytes_9BF3 header now says "the last previously unclassified
  bytes" (rewrapped).  game.asm was regenerated (gen.py) and review.py rerun.  The only source diff
  is these 2 comment lines.
- commentary/uncertainties.md (5 historical lines), commentary/editorial-audit.md (pass-004
  residual) and commentary/progress.md (2 lines): inline "[Superseded by pass-005 ...]" notes were
  added.  The historical text is unchanged.  New sections: the uncertainties.md "Final editorial
  acceptance (pass-005)" section and the editorial-audit.md "Final editorial audit (checkpoint
  pass-005)" section.
- commentary/review.json: editorial_audit = reviewed, with notes and 6 findings (including the
  Manual fallback).
- Backups of the edited files from before this pass are in scratch/final-acceptance-p5/.

## Audit result / verification
- `commentary.py audit` -> ok, byte_identical true, reviewed_regions 583, reviewed_units 684,
  editorial_audit true (commentary/audit.json).  The reading copy commentary/reading-after.asm was
  refreshed.
- A fresh `commentary.py verify` -> ok, byte_identical true; game.asm sha256 ff89427a...a853a.
- input/game.nes is unchanged and maps/current.json == maps/pass-005.json.  Toolkit not modified;
  no new toolkit issues.  No archive/publish actions.

## Residual uncertainties
- The $9bf3-$9bf4 Manual fallback above (meaning unknown).
- Reachability of $964f/$e7c0/$b345/$b495; no-reader blocks; tentative names; sounds not
  auditioned; screen descriptor 3.  See commentary/uncertainties.md and commentary/editorial-audit.md.
