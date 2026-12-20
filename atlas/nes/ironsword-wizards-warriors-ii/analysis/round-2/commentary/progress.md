# Pass 002 commentary

[Previous progress](../analysis/round-1/commentary/progress.md) and the complete previous source and frozen inventory are preserved. The map and state both changed. Compared baseline listings, physical intervals, phase-one records, image and layout before carrying the reviewed edits. [Migration](../analysis/comment2.py) targets this pair of baselines only. Source and review are authoritative.

All 1,225 regions reviewed, covering the header and windows zero through seven. The 1,089 code regions and 119 data regions have 1,543 unit records. The thirteen padding ranges and four unknowns have boundary notes. Checked physical partition, unit spans, names, source locations and review status. No deferred classified ranges. Editorial audit pending.

Ten new static code units from R1-NMI, R1-HUD, R1-PLAYER and R1-PROBE now have entry names and contracts. Updated the probe flag note and HUD mask, split vectors, script pointer and two attribute rows. The destination $23C8 distinguishes these rows from tiles. Revisited all four isolated $60 notes against [redirect evidence](../analysis/redirect/r1/review.md). See [uncertainties](uncertainties.md).

[Verification](verification.json) rebuilt byte-identically. Reading copy refreshed. Both frozen comparisons match current map and state. Scratch 4.8 MiB and free disk 23 GiB at start and handoff.
