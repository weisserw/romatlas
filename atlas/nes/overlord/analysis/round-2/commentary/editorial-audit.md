# Pass-002 editorial review

The current map, state and frozen baseline agree (4318cd33). The complete pre-audit source and its inventory are in analysis/round-2/pre-audit for historical line references (source 3cc88a12). Round 1 references use analysis/round-1/commentary.

Reviewed the full inventory against the carried physical ranges and the seven round 2 refinements. Checked source markers and unit names at the updated locations. Scanned symbol definitions for address suffixes, examined long mechanical branch names and compared the longer routine summaries with their loops, consumers and state changes. Kept established hardware, RAM and table names. Remaining numerical conditions describe actual comparisons, indices or slot counts.

Repaired the reversed count order at file $3A584 in both source and review. CountLocalShips returns before the byte and CountPlanetStates starts immediately after. Renamed branches around the fleet and planet scans, volley trajectory and collision tests, sound command ranges, supply handling, video scheduling, portrait rows and sprite-zero synchronization. Added details to 40 routines, including the signed cargo ceiling, accumulating short-note lengths, crew deduction before fuel validation and the separate source and nametable strides for portrait rows.

The five isolated bytes retain their unknown classification. The inferred sprite entry still lacks a caller. Display of copied code and the binding of the four palette groups remain uncertain. See uncertainties.md. No outstanding editorial ranges. This review concerns readability and reconstruction only. The toolkit audit records inventory and rebuild checks in audit.json.
