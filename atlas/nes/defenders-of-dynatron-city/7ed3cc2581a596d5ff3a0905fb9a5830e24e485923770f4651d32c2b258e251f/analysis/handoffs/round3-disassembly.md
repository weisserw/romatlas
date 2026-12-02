# Round 3 disassembly handoff

## Scope
One disassembly pass from checkpoint pass-002 (99.37%, 1652 unknown). Restored analysis/state.json (classifications
preserved; two Data regions split/re-annotated for L-019/L-020, one table extended for L-023 $C8D0). Baseline untouched,
toolkit not modified, commentary/ not edited. Consumed ready leads L-017, L-019, L-020, L-021, L-022, L-023
(analysis/handoffs/round2-redirect.md; evidence analysis/redirect/r2-redirect-a/). Scripts/logs: analysis/round3/.

## Checkpoint and verification
- Checkpoint `pass-003`: maps/pass-003.json (= maps/current.json = analysis/state.json export), generated/pass-003.
- analysis/pass-003-verification.json: ok=true, byte_identical=true, rom sha256 7ed3cc25...251f,
  map sha256 e2cdf2a3...9d57. map.validate ok.
- 0 observed instruction starts (traces/obs-*, round-2 and redirect cov files) inside Data/Unknown.

## Classification
ROM classification: 100.00% (262150 / 262160 bytes classified; 10 bytes unknown).
(Exact 99.9962%; rounded figure does not mean complete.) Image 131072; Data 98869; Code 32209 (Observed 14363 /
Static 17846). Outcome: INCOMPLETE (10 unknown bytes). Per-bank table: analysis/investigation.md "Round 3".

## Lead outcomes (analysis/leads.json)
- L-019 verified: 72788..72834 split -> generic 8 B, Mode1ColorCycle 8 B (index domain), Code Static $9C54-$9C71.
- L-020 verified: MapLevelList 20 entries (bank 9 $A08B-$A09E); bank 12 $8D2B/$8D2F 4-entry tables.
- L-021 verified: bank 10 $8009 (JMP table entry 4) + $8026-$802F, bank 14 $CE77-$CE81, Code Static ($CE42 maps banks 10/11).
- L-022 verified: $C26F/$C926/$C93D Code Observed (artificial S25/S26); plus 28 Static regions (912 B) fully fetched
  in cov-T3..T5 upgraded to Observed (no natural reachability claim).
- L-017 verified-partial: 21/26 ranges (428 B) Code Static by strict contract check; reachability unresolved.
- L-023 verified-partial: 95 ranges (1155 B) generic Data after per-range boundary review.
- L-004, L-006 superseded (no unknown bytes depend on them; semantic/commentary value only).

## Residual unknown (10 B, 7 runs) and reasons
| physical | bank/CPU | bytes | reason kept unknown |
|---|---|---|---|
| 104716 | b12 $98FC | 60 | lone RTS after JMP $CE56, before code; no reference; dead-epilogue vs padding byte not decidable |
| 112686-112687 | b13 $B81E | a9 f4 | LDA #$F4 stub falling into RTS $B820; no reference; decode-only |
| 116961 | b14 $C8D1 | 18 | just past the 17-entry $C8C0 table domain; may be CLC prefix of JSR-target $C8D2 |
| 117364 | b14 $CA64 | 60 | lone RTS after JMP $CB71, before code; no reference |
| 118866 | b14 $D042 | 60 | lone RTS after JMP $CFFC, before table read at $D043; no reference |
| 124788-124789 | b15 $E764 | b6 15 | after a uniform $84 run; may be LDX $15,Y before JSR-target $E766 (which reads X) or table values |
| 124937-124938 | b15 $E7F9 | 18 60 | CLC/RTS after an RTS, before dref2 data at $E7FB; no reference |
Missing fact for every run: a reference/entry, consumer read with known index domain, or execution evidence.
Prior entry searches (absolute, split lo/hi, RTS-trick, dispatchers; r2-redirect) found none; 27 scenarios never fetched them.

## Gameplay
No new runs this pass (scenarios.json R3-no-new-gameplay): residual tails have no known entry and none were fetched in
S1-S27. Unvisited: blimp destruction / boss defeat (missing fact: blimp reward-object spawn condition) - coverage only.

## Deferred
- Residual 10 B: redirect may try to find consumers/entries (e.g. writers of the RAM vectors $92/$94/$96/$D5/$D7/$C3
  targeting these addresses, or code reading $C8D1/$E764 as data); otherwise they stay unknown.
- 33 partially covered Static regions could be split into Observed/Static slices (provenance detail only).

## Toolkit
No new toolkit issues found this pass (TK-001..TK-003 unchanged): analysis/toolkit-issues.md.
