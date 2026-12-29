# Commentary progress, round 4 (pass-006)

Complete. 2239 of 2239 regions and 1807 units reviewed; verify and audit pass, byte-identical.

- Names, comments and review records carried by physical range from round 3, which is kept whole in analysis/round-3/commentary/ (checksums in analysis/round-3/commentary.sha256). Bounds and kinds are equal in pass-005 and pass-006.
- Changed: the texts at $08:88F6 and $09:A109, re-read with their code, and one sentence in the header of objects.asm. 113 .byte lines with quoted strings are now hex bytes, with the text in a comment where it is text (62 lines); the archive recipe rejects string literals. All other source lines are those of round 3.
- review.json: `round3` says how a region or routine was checked in round 3, `round4` whether its text changed since.
- Map and source names differ only at $06:82E7, on purpose. The map has taken over all entries of tools/map-sync.json. That file is kept unchanged as the record of the round-3 list; the script that wrote it is in the round-3 copy.
- Limits and open points: uncertainties.md.

Remaining ranges: none.

Edit workflow: write changes to `commentary/scratch/editN.txt`, then run in commentary/tools: `setnote.py FILE`, `src.py build`, `check.sh`, `mkchanged.py`, `review.py` (it copies the final audit from editorial.json). `python3 analysis/tools/check_archive_recipe.py` (from the workspace) must print "round trip equal: True". `consistency.py` runs the text checks, `mapdiff.py` compares PRG labels with the map, `check_open.py` looks for references to the entries listed as unused in uncertainties.md. Source files are generated; do not edit them by hand.
