# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Round 1 uses pass-001. The working annotations in ../analysis/editor1.txt cover every direct control destination and all region starts. Integration of RAM names, inventory and fresh reconstruction remains in progress. See uncertainties.md for a possible overlapping lookup.

## Round 1 handoff • pass-001

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

The [buildable source](source/game.asm) now covers all 8,217 instruction starts and all non-code ranges in pass-001. [Review](review.json) contains 296 reviewed regions and 744 reviewed units. Source-line and interval checks cover all 65,552 bytes without holes. No current-source review remains deferred. The final editorial gate is pending.

All 570 distinct call, jump and handler entrances and all 860 distinct relative branch targets have role names, with overlaps between the sets. RAM, hardware and non-immediate operands use symbols. Examples include OAM priority rotation, the signed fixed-point slot integrator, the two-stage object dispatch, formation station ownership, boss link smoothing, raw sound streams and the pulse history ring. The physical PRG slots stay fixed at [0,1,2,3]. CHR selection changes the entire pattern bank.

The [fresh rebuild](verification.json) was byte-identical after integration and after the final naming checks. The [reading copy](reading-after.asm) was refreshed. Map and internal state still match the two frozen baselines. No prior leads consumed. [R1-TWIN](uncertainties.md) asks redirect to check two likely embedded velocity offsets that pass-001 presents as an instruction. The original source view remains intact for verification. The callers of the isolated object scan and sound skip, exact stream boundaries, selected slot parameters and trailer semantics remain unresolved.
