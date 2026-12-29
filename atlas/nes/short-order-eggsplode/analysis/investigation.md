# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly • pass-001

No initial leads, no unresolved physical ranges. [Routes](scenarios.json), [control-flow reconstruction](d1/flow.py), [classification and checks](d1/annotate.py), [verification](pass-001-verification.json). Physical offsets include the header. CPU addresses below carry $ prefixes.

* Validated vectors at 1000A..1000F against $C4AF/$FFB0/$C4EE and observed reset. Static discover_context (budget 500, observed disabled) returned 20 matching candidates, with conservative stops around mapper writes and calls. Local traversal uses the configured toolkit's opcode metadata and all saved ROM roots. It follows both branch outcomes, jumps and ordinary calls with balanced returns, stopping at returns and indirect jumps. All candidate intervals are disjoint and use official opcodes. The $C4AC callback goes via $59, set by $C76C X/Y constant pairs or saved callback restores. $C77B installs an RTS. $C73F consumes the stacked return, so JSR never falls into its words. All 32 inline arrays in the primary pages start immediately after that JSR, have exclusively matching local handler targets and terminate at independently targeted instructions, including cross-table entry targets. Checked each through analysis.pointers, handler decoding, branch/join consistency and lack of operand overlap. No claim of exhaustive natural selectors.
* MMC1 reset pulse and control $1E establish fixed last page. $C045 shifts zero to $FFFF, $C0AB shifts two. Thus [0,1,6,7] hosts title and Eggsplode, [4,5,6,7] Short Order. $9FFF changes between $1E and $1F preserve PRG mode. $BFFF/$DFFF update CHR. The NMI $C4D4 call to $A16D is constrained by $1E zero after switching to Short Order. Unconstrained traversal into FF at physical 217D was rejected. $1E is incremented before calling title, and [4,5,6,7] is observed at this NMI call. No implied execution of the identical 16 KiB second page. Every byte there matches page 0 including independent vectors, handler arrays, routines and bank tail. Static same-address interpretation [2,3,6,7]. Every reset stub has the same vector and mapper setup as the fixed tail, represented with the corresponding upper placement. MMC1 reset can immediately change the active copy. No assumption that all copies actually run.
* Standalone 2AA5..2ACB has internal target alignment, count-controlled OAM hide loop at stride four, blink phase, valid return and mutually consistent surrounding sprite handlers. No demonstrated caller. Inline tables aside, checked gaps against indexed references and contiguous sprite, tile, color and audio layouts. Data regions carry evidence in the map. Large blocks include internal subformats whose individual boundaries are unresolved. Candidate JSR/JMP byte sequences in these fields break the repeated records and lack supporting instruction flow. The exact repeated display suffix at 3956 and B956 ends before an identical FF tail. Masked channel selection, 71 slot-aligned sound records and first sequence address constrain the D114 header area. CHR is 8 MMC1 pages of planar patterns including blank tiles.
* Trace details intentionally discarded, aggregate_dropped zero for each selected window. Each d1 JSON stores summary then [file offset, CPU PC, bank slots, hit count] rows. RAM execution in the failed initial mixed player mode did not add ROM roots. Script d1/annotate.py targets only the empty initial map. Resume from state.json instead. No unchanged failures need replay.

### Physical bank ledger for pass-001

|8 KiB bank|Code|Noncode|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|8044|148|0|
|PRG 1|2998|5194|0|
|PRG 2|8044|148|0|
|PRG 3|2998|5194|0|
|PRG 4|7790|402|0|
|PRG 5|6298|1894|0|
|PRG 6|3756|4436|0|
|PRG 7|26|8166|0|
|CHR 0–3 each|0|8192|0|

## Round 1 redirect • pass-001

[Control, data and gameplay review](redirect/r1-context/review.md) confirms empty unknown complement. No classification proposals or unresolved structural conflicts. Supported 71 sound spans and the title mask and patch formats. Natural Power Pad timing remains untested.
