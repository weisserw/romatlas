# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 observations and decisions
- Verified raw baseline first; input hash unchanged. Actual title identifies George Foreman's KO Boxing. Manual routes recorded in gameplay.md.
- Fetch-backed structural code from 20-frame startup, initial match, representative mechanics, artificially initialized stages 4/8/11 and credits. Exact roots/views preserved in round1/*contexts.json; detail drops are intentional bounded-buffer loss, all retained aggregate summaries report no aggregate drops. Initial shared-API button/pressed attempts did not press NES buttons; replaced with complete buttons arrays (scripts retained as history).
- Static vector entries E24A/E336/E222 in bank15. Rooted static control graphs stop at calls/writes; explicit JSR callee-entry closure yields +179 bytes over three waves, last wave zero. No return-bank assumption added. All arbitrary linear-bank*.txt decodes are inspection only and not blanket code claims.
- Dedicated CHR physical backing classified Image, iNES header and vectors Data. Noninstruction repeated rectangle-like slices classified generic Data after exact pattern/boundary inspection; full original schema/consumer unresolved, so no full bank or semantic-table claim. Record parser stopped where layout changed; unknown suffixes retained. ASCII prose/names classified Text with exact physical extents and zero terminators where present.
- Consumer tables: F24F 12-byte bout selector (high flags/low opponent); 9D96 thirteen data-record pointers, bounded X=12..0; password data 8CB4..8CD7 twelve triples. Proposed full 45-byte password table rejected: comparator scans 15 groups but observed code starts 8CD8, so extra nine bytes are code-backed comparisons, not data extent. Twelve-bout domain plus independent code boundary supports narrower 36-byte slice. This is structural inference; natural selection of every entry unresolved.
- Broad source-backed progression: RAM0362 selects championship bout; F238/F243 derive035C/034C; ED9A initializes profiles/match. Starting clean boxing snapshot, patch0362 to4/8/11,0349=1, finish operation, PC=ED9A,stack=FF. Four profile/card Start presses with releases and bounded waits reach distinct live later fights. Ending: final live snapshot,0362=11,034B=0,PC=EE44,stack=FF; actual credits observed. These are artificial-state observations, not natural routes.
- Failed belt shortcut: same direct win branch with index3 produced corrupted graphics (`round1/belt.ppm`), so belt is attempted, not visited. Branch assumes cleanup/scene/NMI state from genuine finished bout; writing index alone is insufficient. No toolkit defect inferred. Do not retry unchanged; redirect should establish cleanup/NMI contract or force a genuine match outcome.
- Health probes from clean boxing snapshot:036F=0 triggered opponent knockdown/count/recovery;036E=0 triggered Foreman knockdown/count. Budget6 traced+120 untraced+2 traced frames each, in transitions.py. Source initializes both energy fields to40 atF0DE..F0E3 and recovery caps at40 atF25B..F26E. No arbitrary RAM brute force.
- Connected profile consumer followup completed rather than deferred: observed $8FE2 context[14,1,0,15], pointer destinations bank1:$B58D..$BE36. Header bytes10/11 equal both ASCII name lengths; three zero-terminated strings per record and independently sorted pointers agree on every adjacent endpoint. Added unknown twelve-byte headers and short names as specific Data/Text fields, retaining prior classifications. Evidence profile-records.json.
- Modes completed: actual Two Player profile; password editor digit/select/commit/move and invalid submission. Full second-controller match not needed after representative live fights; original manual/guide discrepancy remains editorial uncertainty.
- Easy-gain handoff is phase-local, not terminal exhaustion. Redirect has concrete mapper-return and compact-record-format research leads L004/L005; L003 clean belt scene prerequisite remains blocked. No full rejection review required or claimed here. Unknown complement is explicitly preserved for next phase.


## Final counts and verification
ROM classification: 79.14% (311215 / 393232 bytes classified; 82017 bytes unknown).

| PRG bank | Code | Data | Text | Unknown |
|---:|---:|---:|---:|---:|
| 0 | 1324 | 181 | 0 | 6687 |
| 1 | 0 | 156 | 2247 | 5789 |
| 2 | 0 | 0 | 0 | 8192 |
| 3 | 0 | 0 | 0 | 8192 |
| 4 | 0 | 0 | 0 | 8192 |
| 5 | 0 | 0 | 0 | 8192 |
| 6 | 0 | 225 | 0 | 7967 |
| 7 | 0 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 0 | 0 |
| 9 | 0 | 1307 | 0 | 6885 |
| 10 | 0 | 8192 | 0 | 0 |
| 11 | 0 | 2945 | 0 | 5247 |
| 12 | 0 | 8192 | 0 | 0 |
| 13 | 0 | 320 | 0 | 7872 |
| 14 | 2619 | 62 | 631 | 4880 |
| 15 | 4252 | 18 | 0 | 3922 |

Header16 Data; CHR0–31 each8192 Image/0 unknown. Exact complement/counts round1/counts.json. Verified pass-001-final2: analysis/pass-001-final2-verification.json, generated/pass-001-final2/game.asm. Final JSR closure call2-closure-results.json has zero gain in every wave. Tiny known-data tails classified via alternate compact-cell interpretation in tails.py. Remaining ready research L004/L005 and failed clean-belt prerequisite L003; this is a nonterminal phase handoff. No toolkit issues found; toolkit-issues.md.


## Round 2 disassembly — completed single pass, all bytes structurally classified
ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

Independent review accepted76848StaticData+5169StaticCode. Evidence: round2/structural-review.md, independent-decode.json, audit.json, annotation-results.json. All2345new instruction starts exactly redecoded with effective physical-bank arithmetic; no overlapping claims/conflicts. Manual consumer/stack/mapper review is separate from this consistency check. No new Observed annotations or natural reachability claims. Tiny0A64 pairs and softwarePCM extra9bytes remain generic Data; FA92 unwind is not called balanced. Existing classifications, historical evidence and commentary source preserved.

| PRG bank | Code | Data | Text | Unknown |
|---:|---:|---:|---:|---:|
| 0 | 1450 | 6742 | 0 | 0 |
| 1 | 0 | 5945 | 2247 | 0 |
| 2 | 0 | 8192 | 0 | 0 |
| 3 | 0 | 8192 | 0 | 0 |
| 4 | 0 | 8192 | 0 | 0 |
| 5 | 0 | 8192 | 0 | 0 |
| 6 | 0 | 8192 | 0 | 0 |
| 7 | 0 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 0 | 0 |
| 9 | 0 | 8192 | 0 | 0 |
| 10 | 0 | 8192 | 0 | 0 |
| 11 | 0 | 8192 | 0 | 0 |
| 12 | 0 | 8192 | 0 | 0 |
| 13 | 90 | 8102 | 0 | 0 |
| 14 | 5133 | 2428 | 631 | 0 |
| 15 | 6691 | 1501 | 0 | 0 |

Header16 Data; CHR0–31 each8192Image/0unknown. Unique kinds{'Code': 13364, 'Data': 114846, 'Image': 262144, 'Text': 2878}, all677regions have evidence. Exact unknown complement is empty in round2/counts.json. No raw fallback counted.

Saved analysis/state.json and exported maps/current.json; both SHA2566f0b831bc06db80a771afbc59c3e31a670c32b0e62357e882bad33db1ce52304. New verified checkpoint pass-002-structural: maps/pass-002-structural.json, generated/pass-002-structural, analysis/pass-002-structural-verification.json; ok=true/byte_identical=true. Input SHA256 unchanged9c65a6720c887ebe094a1f5e25a2041800d7c36c95365fe63c3f18c27530a10b. Baseline/checkpoints preserved. Execution coverage unchanged from prior rounds and remains separate.

L004–L007 verified structurally; L003 clean EDD9/PASSWORD award route already verified and reused without repeating unchanged gameplay. Broad natural menus/fight mechanics and artificial mid/late/final bouts/ending are in scenarios.json; ordinary full championship victory is unclaimed. No residual code/data frontier remains. Next phase is full current-source commentary for the new checkpoint, then coordinator final editorial/map/fidelity gates. Whole-ROM completion is not declared here.

No toolkit issues found; analysis/toolkit-issues.md. No toolkit edits, archive execution, publishing, deletion or cleanup. All outputs local; phase servers stopped.
