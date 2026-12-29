# Commentary progress

Round 3, final acceptance: baseline prepared again from pass-004. Annotations, source text, notes and review records of round 2 were carried over by physical range. The round 2 commentary is preserved in ../analysis/round-3/commentary-round-2/.

| Item | Count |
|---|---|
| Review regions reviewed / pending | 891 / 0 |
| Review units reviewed | 533 |
| Region records carried with the same text / revised | 885 / 6 |
| Global labels / branch labels, all named by role | 698 / 588 |
| Generated or address-based names left | 0 |
| Routines and tables without a comment | 0 (music voice tracks are covered by their song's comment) |
| Bytes that are data only by authorized fallback | 2 (files 12787 and 25491), not proven |

- Changed: the notes on the two fallback bytes, and the comments of `TaskFollowSongBeat`, `UpdateCookieMonster` and `RunMachine`. No name and no instruction changed.
- This pass checked the changed places and a sample of routines. It was not a full reread. The exact scope is in `editorial_audit` in review.json.
- Editorial audit: reviewed.
- `source/` is built from `annotations/` by `../analysis/tools/srcgen.py build`. Edit the annotations, build, then run `../analysis/tools/review.py`. The build refuses to run if source/ was edited by hand.
- Verification: byte-identical (verification.json, audit.json). reading-after.asm is current.
- Archive repair, 2026-12-28: six text tables now use slices of the ROM image instead of quoted strings. The six region records were reviewed again. See archive-repair.md.
