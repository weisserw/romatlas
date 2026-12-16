# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 001 active review
Input: maps/pass-001.json and analysis/state.json; prepared frozen baseline and initial byte-identical source. All emitted instruction spans inspected across physical PRG banks 6,8,9,12,13,29,30,31. Draft semantic units recorded in analysis/commentary-round-001/edit.py for banks6,8,9,12,13; these edits have not yet been applied. Remaining application frontier: define full semantic units for banks29 ($3a010..$3c010),30 ($3c010..$3e010),31 ($3e010..$40010), then apply all names/comments and RAM/hardware aliases, mark actual reviewed scope, verify and refresh reading copy. All data/unknown notes and review scaffold updates remain to apply. Status active, not successful.

### Applied batch 1
Applied full current-source batch: 7,147 instruction starts, 163 coherent semantic units, 258 RAM/hardware aliases, every data and unknown interval locally annotated. All 2,210 scaffold regions reviewed; final editorial_audit remains pending. Verified byte-identical after application (source hash e6f205ea59a3bc1a8a986df0d00cf566b441d816c2279bff0e6e5a6799e5fce6). Remaining active polish: reduce unnecessary per-instruction labels, improve concrete helper/control labels, consistency/uncertainty review, final fresh verify and reading copy. Not yet handoff.

## Round 001 completed current-source readability
Input: maps/pass-001.json / analysis/state.json, frozen commentary/baseline.json and before/. Output: commentary/source/game.asm and refreshed reading-after.asm. Covered all physical bytes 0..393232 in the review partition: 2,210 reviewed regions, 163 code units (7,147 instructions /16,012 bytes),20 named data structures; all remaining classified generic data and463 unknown intervals have local role/boundary notes. Coverage report: analysis/commentary-round-001/coverage.json.

Added coherent purpose/algorithm/calling-contract explanations across object banks6/8/9, sound banks12/13, player/scroll bank29, collision/inventory bank30 and fixed services bank31. Established mechanics use258 shared hardware/RAM aliases plus35 level-local aliases and named input/audio/task constants. Added197 explicit helper names; branch/veneer names describe destination mechanics where supported. Removed surplus instruction labels to keep the listing readable. Preserve numeric unresolved IDs/CPU aliases and state-specific field reuse rather than invent semantics.

Final verify: byte_identical=true, source game.asm SHA256 79172499526ccb2a4a350a1c0b617b7b09a8fe0a74ccabf4430d42e3e4188472; input SHA256 e667b9dc03006f44b3b3ec3201d95fe4f4c3dd98bcf0510cafd7af50636663be. Fresh verification.json and reading-after.asm produced. Source-location references refreshed by immutable physical instruction offsets. Map checkpoint/baseline unchanged. No pending current-source readability ranges; unresolved mechanics and structural questions are in uncertainties.md. Final editorial_audit intentionally pending for later acceptance; this phase does not establish full-ROM classification.

Toolkit report unchanged: NES-001 confirmed documentation/input-validation issue, no blocker and no new findings. No toolkit modifications, redirect/disassembly, publication, archive or cleanup performed. Disk29GiB free; no exploratory scratch cleanup required.
