# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 001 redirect
Fixed PRG [0,1,2,3]. Inspect physical $0451 ($8441) for one-byte Data. ContinueClock compares the counter with ten, loads $21D5 and Y=1 at $8417–841C and calls QueueRow with the embedded pointer $8441 at $8420. CopyRowByte starts from Y=$FF, advances to zero and reads one zero tile to clear the tens place before decrement. Check this against the continue scenario in analysis/scenarios.json and adjacent back edge and SoundTestLoop. This corrects a gap in the first disassembly without modifying its map.

ValidateEntry compares raw key indices 3,1,11,19 or 19,19,20,1 before digit checks. KeyNeighbors and KeyPositions give routes to select them on the password screen. Confirm that BrowserEnabled reaches BrowseStages from each mode if a natural stage-selection route matters.

Other unknown bytes remain as recorded in analysis/progress.md. The jumps and returns near the queue, menu and motion helpers lack demonstrated callers. Test candidate destinations for independently satisfiable stack and register requirements. In particular the possible jump at $8727 reaches $8883 where the drag path needs direction scratch and active selection. The bytes at $A1F9 could pass exhausted pair-scan X into AppendStackBlock, which expects an object offset, so examine alternatives before accepting a combined routine.

The packed board at $C50F still has the model discrepancy documented in analysis/investigation.md. Confirm actual bit reads and indexed writes during the 16-5 load before extending that interpretation. The fourth Gravnic record byte, the full flash-table tail and individual sound-stream boundaries remain unresolved. Data comments use references from analysis/map1.py and inspected consumers, including the packed panel and audio channel formats. Shared scratch names indicate reuse. Corresponding subsystem aliases describe local roles.
