# Round 1 disassembly handoff

Incomplete; this is a phase handoff, not terminal exhaustion.

ROM classification: 21.78% (35680 / 163856 bytes classified; 128176 bytes unknown).

Exact current checkpoint: maps/pass-001-connected.json; generated/pass-001-connected; analysis/pass-001-connected-verification.json. Map SHA-256 3737ba6730484f4d1acb9c8a743f86b235ff5a42369ce6e33b238b6c01755fa2. Internal analysis/state.json and maps/current.json match this map. Validation and fresh ca65/ld65 reconstruction passed; byte_identical=true. Input SHA-256 remains 9f01282adf20f1b3d431a1502a483c7fc2c5d215746fd37f4c2864fe62d2672c.

Classified: 1122 Code, 32768 Image (CHR), 1790 Data bytes; 58 annotated regions. Header and CHR section follow exact parsed iNES boundaries. Static code includes reset/interrupt entries in each 32 KiB PRG page, bank0 initialization, PPU/palette/audio helpers and a verified bank1 name-table-clear path. Exact uniform PRG runs (1674 bytes total) were inspected with neighbors and known references before generic Data annotation; no original fill purpose or original object layout claimed. Complete physical unknown complement is unknown.json; per-bank counts are counts.json.

All classification is Static; no observed fetches or execution coverage. Runtime is blocked by documented mapper66 rejection, not by unknown RAM contracts. All gameplay milestones including startup, later areas/bosses, endings and RAM shortcut experiments are unavailable with configured binary. See ../../scenarios.json and ../../toolkit-issues.md (NES-001: one missing feature, no confirmed/suspected bugs). Toolkit unchanged. External GxROM documentation request failed; no external game identification or gameplay claim made.

Static evidence: discover-bank*.json, expanded-decodes.json, walk-decodes.json, walk-nodes.json, walk-listing.txt, rpc-annotations.json and rpc-connected.json. Scratch/reproduction scripts static.py/expand.py/walk.py are bounded custom static traversals using supported RPC, not toolkit changes. Safe call continuation analysis rejects unknown mapper effects; indexed writes to RAM are allowed only when the full effective range cannot reach $8000. A corrected pending-call safety check was applied before classification. Shared bank trampoline was independently inspected: $FFDC pulls stacked return address, adds one, pulls saved bank, runs $FFBE then jumps through $17/$18. Replicated code establishes structural contracts, not natural reachability.

Connected static path: bank0 $996F gives Y=8 to $983F; table at $9852 gives bank1 $800C; $8046 clears both name tables through $808D, then jumps $FFDC to restore bank0 and continue $9851. This proves continuations $9974, $8C82 and $8364 under the inspected stack contract. Calls/direct branches and safe indexed RAM-store continuations were followed beyond the initial lead rather than stopping at discovery's conservative barriers.

Next redirect avenues (no ready incoming leads existed):
- R1-BANK1-Y10: bank0 $8C8C loads Y=$0A, $8C8E calls $983F. Resolve bank1 $800F JMP stub, inspect its connected graph and bank-return behavior; then justify $8C91 continuation. This is a concrete high-confidence static route, not a runtime experiment.
- R1-BANK3-Y4: bank0 $8CE5 A=0 -> $98E0 sets pointer $14/$15=$8040, preserves X/Y, sets Y=4 at $98FF and calls $988B. Its bank3 table starts $989E. Inspect selected pointer and related consumer, follow code/data graph and return. Needed fact is bank3 callee contract and indexed data consumer, not natural selector proof.
- R1-NMI-DISPATCH: bank0 $802D doubles $FA and obtains word from $803E/$803F then JMP($0000). Inspect nearby data/layout, writes to $FA (startup sets 5 at $8364), and supported selector5 target. Avoid claiming complete table extent from a single selector; classify surrounding obvious non-code independently if justified.

No terminal rejection/exhaustion claim. Remaining startup bank calls require connected bank/callee/data analysis; runtime cannot assist. Redirect should continue these related concrete avenues before deciding another disassembly cycle. Commentary should cover the full current generated source; prose labels are only a starting point.

Historical checkpoints retained: pass-001 was accidentally created while the map remained empty after a rejected annotation ID request; it is fidelity-only and superseded. pass-001-classified is the initial classified batch; pass-001-connected is authoritative. Annotation error was API usage (new regions require id=0), not a toolkit defect. No prior evidence deleted.
