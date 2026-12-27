# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass-001b · current classified source reviewed

The frozen map and analysis state match the current pair. [Source](source/game.asm), [reading copy](reading-after.asm), [inventory](review.json) and [verification](verification.json) are local. Reviewed all 1,144 physical entries across the 16-byte header, all 16 PRG slots and all 16 CHR banks. The 1,705 unit records include fragments at evidence boundaries. The 963 code regions cover 17,443 instructions. All direct control transfers have named targets. The listing uses 2,504 labels and 914 symbols with explicit overlays for shared storage. Tables include symbolic state and screen directories, command, modulation and effect vectors. The 16 CHR banks use paired 4 KiB selectors and planar tile notes.

Some starting points in game.asm are InstallState (20912), ConfigureObjects (21886), DrawObjects (21456), DrawRoadSplit (22207), DriveCars (5170), ApplyImpactSpeed (7777), QueueDragColumns (14814), TestRefill (13507), StepEnvelope (20148) and ReadPatternList (20283). The source distinguishes the state shadow from hardware page selection, the road views from racer indices, and the separate timing of visible and requested gears. Setup, projection, split timing, the drag and road callbacks, naming, result screens and the competing audio drivers were reviewed in the callers' effective windows.

[Uncertainties](uncertainties.md) records six gaps and overlapping entry questions. No classified ranges remain deferred. All six unknown intervals have boundary notes and retain their baseline status. Current-source readability is complete for this checkpoint. The editorial audit remains pending. This phase made no changes to structural classification. Local annotation aids in ../analysis/c1 apply only to this frozen input and should not be run over later work.

Rebuilt the annotated source after editing the listing and again after resolving callback words, screen records and RAM aliases. The final fresh verification matched SHA-256 210ebd9ddf4134926301ebf539ee20abc805255cd681747f3f73abfe831e2dd3. Source SHA-256 c8e162b6d2ccd58feb9fc55414dfb6af3f0b55ab239361f7fc11ebb73dd94bfe. Refreshed reading-after.asm with commentary.py read. Checked contiguous coverage through file offset 262160 exclusive, all inventory statuses and source locations. No editorial audit run. See [toolkit issues](../analysis/toolkit-issues.md) for NES-001, one missing feature for alternate boundaries, no new blockers.
