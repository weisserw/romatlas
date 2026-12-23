# Round 2 commentary handoff

- Status: complete on pass-003; map unchanged. Final audit passed (commentary/audit.json).
- 1449/1449 regions and 2496/2496 units reviewed, none pending. 742 data regions have comments generated from decoded fields by commentary/tools/render.py; their entries say what was not read.
- Rebuild byte-identical (commentary/verification.json). Reading copy: commentary/reading-after.asm.
- Round-1 commentary is intact in analysis/round-1/commentary (hashes checked).
- To edit: change commentary/notes/ or tools/render.py, then run tools/build.py --write, tools/review.py and commentary.py verify.
- Main finding for redirect: S1, tool numbers are item record byte 1, not item numbers.
- Room C8A2 is now RocCapture (was read as a wolf scene). The four castle duel answers are symbols 0, 1, 2, 3 in order.
- Open: twelve structural questions and nine regions of unknown role (commentary/uncertainties.md). The two suspected bugs were not run.
- Read-through and its limits: commentary/editorial-audit.md.
- Toolkit: no new issue.
