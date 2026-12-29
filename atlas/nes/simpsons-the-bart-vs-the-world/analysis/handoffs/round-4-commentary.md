# Round 4 commentary handoff

Input: maps/pass-007.json. Map and classification unchanged.

## Result
Complete. 8,074 regions and 4,367 routine units reviewed, none pending. The editorial audit is recorded in commentary/editorial-audit.md
and `commentary.py audit` passes with byte identity. The reading copy is refreshed.

## Applied
- L021 and the optional wording list of round-3-redirect.md, completely.
- Names for the new boundaries in banks 10 and 16, and the length words of the room maps.
- Sprites: 31 sets (about 560 frames) compared with their pictures. About 18 groups of meanings corrected; see commentary/progress.md.
- Counts: 164 comments read against the code. One new error corrected, six comments made more exact.

## Left open
- No independent sample was taken after these changes. The self-check (seed 40417, 50 items, 0 wrong) does not replace one.
- The evidence text of the map says "open door" and "closed door" for 10:999A and 10:99A1. The pictures show Moe's serving and resting
  arm. Correct it if the map is edited again; kind and extent are right.
- Open meanings: commentary/uncertainties.md.
- analysis/annotations.json and analysis/current-audit.json do not exist. commentary.py does not use them; they are only named in the
  file list of archive.py. They were not created.

## Files
- analysis/round-3/: preserved commentary, notes, tools and SHA256SUMS.
- analysis/round-4/: contact sheets, scene pictures, count-comments.txt.
- analysis/tools/: r4_sheet.py, r4_bar.py, r4_patch.py, r4_counts.py; in commentary/: objuse.py, round-4-credit.json.
