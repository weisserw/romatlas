# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 accepted static batches

Baseline verified, ROM physical metadata and all three vectors inspected. Fixed mapper3 PRG contexts [0,1,2,3]. `static-vector-graph.json` retains 12,027 aligned starts and references after the one known constant-branch false fallthrough was protected by a 26-byte sound-data barrier. Direct paths, calls and return continuations yield 24,775 code bytes. No instruction-start overlap remains. Original hypotheses (`scratch/static-candidates.json`) retained as superseded evidence.

The data barrier at file $75D7..$75F1 lies between LDX #$41/BNE $F595 (always branches) and independently targeted real code at $F5E1. Two indexed sound parameter consumers justify data; no generic-data inference from lack of execution alone.

Large generic data pools were inspected by boundary, whole-pool bytes, graph references and adjacent routines. Exact ranges (end exclusive): $0010..$07AE, $3367..$3D7D, $6847..$6DC7, $70A7..$7425, $77D7..$7977, $7E45..$8007. The first two contain many indexed/pointer consumers and repeated object/display records; the next two show PPU address/count/tile sequences and palette prefixes alongside other parameters; last two have sound sequencer record/index consumers and repeated note-value patterns. These are coarse Data classifications, not claims of one uniform schema or exhaustive semantics. `static-vector-graph.json` supplies references; `scratch/code.txt` supplies adjacent consumers; immutable input supplies bytes, and `state.json` records exact evidence and physical ranges. Boundaries are known-code endings/beginnings. Accepted observed fetches checked against classifications have no data conflict. CHR section separately Image by cartridge physical layout.

Self-contained orphan routines at file $1575..$15BC, $2065..$2087, $671A..$6791 have bounded loops, meaningful RAM/OAM/record operations, established callees, exact branches and return contracts. Static classification does not claim caller selection. $79B0..$79B2 is the LDY #$7F prologue for the adjacent pulse writer, matching a second established sweep-default writer.

The final 3-byte candidate $7481..$7484 was initially left unknown because an unreferenced JSR alone is insufficient. Narrowed claim after independent-contract review: JSR $F46A balances its stack and preserves A while writing pulse control/sweep from X/Y; return falls directly into independently established $F474 pitch setter, consuming preserved A as table index and returning normally. The composed A/X/Y/return-stack contract plus exact adjacent routine boundaries supports Code without claiming a caller. Full evidence is in the `ConfigurePulseAndPitch` annotation. This corrects the former overbroad requirement for a known caller rather than repeating an experiment.

All bytes structurally classified in map; editorial/readability and whole-ROM acceptance remain coordinator gates. No toolkit edits.

## Round 1 runtime and verification closure

Broad stage coverage: DK natural barrels; artificial stage3 elevators and stage4 rivets; Jr natural vines, artificial stages2 springboard/vines,3 electrical platforms,4 chains/keys. Standard initialization transitions exercised rather than stage number alone. All patches, releases, frame budgets and milestone capture links are in scenarios.json. DK selector2 is deliberately skipped by code and the attempted invalid configuration is not a valid milestone. No repeated blind RAM manipulation.

DK rescue: restore rivets, set $C1..$C8=1 (eight collected-rivet flags), run 5x120 frames; $8F82 scanner invokes completion, stage4->1/loop0->1 and falling Kong/heart scene appears. Previous direct $9A/$044F manipulation did not perform prerequisite stage increment; retained as unsuccessful. Jr rescue: restore keys stage, set completed-key count $53=6, run6x120; $C5B4 consumer triggers cage rescue then stage1/loop1, confirmed image. Both are artificial-state observations, not natural reachability proof.

Full representative trace audit: representative-coverage-audit.json and representative-observed-addresses.json, 3033 unique physical ROM starts /5987 bytes. Effective PRG [0,1,2,3]; zero non-code annotation conflicts; starts all present in accepted static vector graph. Detail capacity0 intentionally drops detail while retaining aggregates; coverage fully paged. Snapshot provenance retained, inputs explicitly reasserted after restoration.

ROM classification: 100.00% (49168 / 49168 bytes classified; 0 bytes unknown).

Final role counts Code25004/Data7780/Image16384. Per-bank counts are in progress.md. Latest verified checkpoint pass-001-reviewed: validated map, generated source and byte-identical verification. Header16; PRG code/data by bank0=6242/1950, bank1=5610/2582, bank2=8192/0, bank3=4960/3232; CHR2x8192 Image. All35 region annotations include evidence. Meaning/call selection remains unresolved for some statically identified helpers and coarse data substructures; these are not unknown structural bytes. Independent commentary and editorial scrutiny still required. No toolkit issues found; toolkit-issues.md retained. No deletion or publishing.

## Round 1 redirect

Complete research record: analysis/redirect/round1-20261204-static-review/results.md. Exact unknown complement is empty. Static source investigation resolved an overbroad orphan claim: QueueJrHudRefresh command$30/parameter$F9 selects table $B703->$E70A, CompareJrDecimalRecords, with Work1=0 and Work0=$F9; this is a production static selection route, not newly observed execution. Verified editorial lead R1-JR-COMPARATOR-DISPATCH requires coordinator uncertainty-note correction. Remaining pulse entry, mixed-pool/sequence, bank and progression questions were assessed against primary source/evidence without finding a structural contradiction or useful unresolved next experiment. No classification proposal or empty follow-on cycle. Final editorial acceptance pending; handoff analysis/handoff-redirect-round1.md.
