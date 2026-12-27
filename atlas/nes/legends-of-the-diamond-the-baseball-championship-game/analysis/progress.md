# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active
Input initialized workspace 785de8d1, no checkpoint or incoming leads. Baseline pending.

## Round 1 disassembly · pass-001 · incomplete

ROM classification: 100.00% (393218 / 393232 bytes classified; 14 bytes unknown).

Rounding masks 14 single-byte gaps. Internal map has 1374 evidenced regions. Code 48121 (37551 Static and 10570 Observed), noncode 345097 (62905 Data, 20048 Padding and 262144 Image). Header 16 data. Each of CHR 8 KiB groups 0–31 has 0 code, 8192 image, 8192 classified, 0 unknown. PRG counts use physical 8 KiB indices.

|Bank|Code|Noncode|Classified|Unknown|
|---|---:|---:|---:|---:|
|0|0|8192|8192|0|
|1|600|7592|8192|0|
|2|351|7841|8192|0|
|3|5021|3170|8191|1|
|4|1248|6944|8192|0|
|5|5184|3007|8191|1|
|6|2986|5203|8189|3|
|7|1686|6506|8192|0|
|8|3807|4381|8188|4|
|9|5755|2437|8192|0|
|10|2743|5449|8192|0|
|11|143|8049|8192|0|
|12|1290|6902|8192|0|
|13|2307|5885|8192|0|
|14|7507|684|8191|1|
|15|7493|695|8188|4|

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both byte-identical to workspace SHA-256. map.validate succeeded, [state](state.json) saved, [current](../maps/current.json) exported and checkpoint map hash 1a1fe98f61b626f27441b113d1b10de2a8541aa928807dda68cda9d3cbe796c4 verified. [Generated source](../generated/pass-001/game.asm) diagnostics empty. No incoming leads or prior classifications. No editorial review yet. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Routes](scenarios.json) and [manual research](gameplay.md) document gameplay. 3871 naturally fetched instruction starts (7939 bytes) and 1227 further starts (2631 bytes) on patched branches, aggregate union 5098. Startup full-trace trial timed out under 30 seconds, discarded. Short traced windows completed with no aggregate losses. Detail intentionally discarded at capacity zero. [R1 graph](r1graph.py) and [annotation plan](r1map.py) preserve candidate decisions. See [investigation](investigation.md) for basis and remaining questions.

Unresolved physical hex offsets 6895 A499 CD1D CF3C D65B 11674 117CB 11847 1187D 1C0D9 1E7FA 1F6C2 1F6FC 1F81F. All $60. No ordinary direct edge or sampled fetch established these as entry points. Compare banked return stubs, inline dispatch tails, adjacent record boundaries and alternate entries in redirect. Further ordinary pitching or replaying title sequences offers little discrimination here. Later credits, fielding, unvisited modes and natural tournament progression remain unverified. Proceed to commentary then redirect.

## Round 1 · commentary active

Input pass-001, no incoming leads. Coordinator confirmed current map hash and reported rounded percentage with residuals.

## Round 1 · commentary handoff

[Current-source review](../commentary/progress.md) covers all classified banks, header and CHR with boundary notes for the 14 remaining bytes. [Local source](../commentary/source/game.asm), [inventory](../commentary/review.json), [fresh byte-identical verification](../commentary/verification.json), [refreshed reading copy](../commentary/reading-after.asm). No classification changes. The 393218 classified bytes and 14 unresolved singletons remain as in pass-001. [Redirect questions](../commentary/uncertainties.md) include the independent index bounds excluding $11847. Final editorial audit pending.

## Round 1 · redirect active

Input pass-001 and verified commentary. No lead IDs consumed or produced by commentary. Check all 14 residuals and remaining progression opportunities.

Redirect r1-boundaries, pass-001. [Plan](redirect/r1-boundaries/plan.md) and [pointer and control comparisons](redirect/r1-boundaries/check.txt) recorded. Dispatch tails lack the inline case-zero return seen in banks 3 and 7. Replaying artFly with a later presentation edit reached roster portraits. Remaining frontier is roster fade, reset and field case two.

## Round 1 · redirect incomplete, coordinator review pending

Resumed r1-boundaries from saved ending, return and field evidence at pass-001. [Rejection review and exact ledger](redirect/r1-boundaries/review.md) compares the pre-trim population, accepted controls, cross-bank aliases and bounded consumers. [Scenarios](scenarios.json) reached a terminal message and initialized field play artificially. No sampled residual fetch. [Empty lead pass](leads.json), 0 proposed and 0 accepted. Unchanged 393218/393232 classified, 14 ambiguous $60 bytes. No toolkit issues found.

## Round 1 · coordinator rejection review and final acceptance

Accepted [r1-boundaries](redirect/r1-boundaries/review.md) as terminal incomplete on pass-001. No incoming or outgoing lead IDs. Compared [graph controls](redirect/r1-boundaries/cohort.txt), [pre-trim gaps](redirect/r1-boundaries/population.txt), [word collisions](redirect/r1-boundaries/collisions.txt), [sampled windows](redirect/r1-boundaries/compare.txt) and source. The repeated title handlers already transfer to the shared exit and their nearby conditional branches select a different return. Both setup jumps also bypass the lone byte. Pattern recurrence supports a boundary convention, but the extra byte could be an inert separator or an independent return in each case. The matched control returns have a separate path explaining their stack effect. This is a distinction in positive evidence, not a caller requirement. The dispatcher removes the stacked pointer and reads pairs, leaving no single-byte continuation. The FF-terminated four-byte queue payloads and two bounded title lookups end before the disputed suffixes. Excluding those consumers supplies no affirmative noncode evidence for the isolated bytes. No corrected classification, discriminating follow-up or unfinished progression shortcut identified. Configured store and map validators passed. Final commentary acceptance pending on unchanged pass-001.

## Round 1 · terminal incomplete handoff

ROM classification: 100.00% (393218 / 393232 bytes classified; 14 bytes unknown).

Rounded percentage only. [Pass-001](../maps/pass-001.json) remains the input and output checkpoint, SHA-256 1a1fe98f61b626f27441b113d1b10de2a8541aa928807dda68cda9d3cbe796c4. Current map, store and frozen baseline match. Recomputed totals and physical complement agree with the disassembly table and [14-row ledger](redirect/r1-boundaries/review.md). [Lead history](leads.json) has no ready work. No toolkit issues found ([report](toolkit-issues.md)).

[Final commentary](../commentary/progress.md) covers all classified source and explains the remaining boundaries. [Audit](../commentary/audit.json) passed for 1388 regions and 2475 units. [Verification](../commentary/verification.json) confirms a byte-identical rebuild. Checked source digest 4f1499b70d4faf122b5140c2dc3a36068104740894a1231f91947fb85bf3ac30 and [reading copy](../commentary/reading-after.asm) against the edited source. [Gameplay notes](gameplay.md) preserve final replay details. [Archive options](../archive-options.json) select both additional Markdown records, with no unaccounted or disposable Markdown. No archive, cleanup or publication performed. The workflow ends here with structural ambiguity outstanding.
