# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly in progress

Initialized workspace, no prior checkpoint or leads. Baseline pending.

The baseline validates and rebuilds identically (analysis/baseline-verification.json). The internal title and English name screens identify Tombs & Treasure. Static vector discovery (r1/vectors.json) and recovered banked dispatch, compressed images, object actions, script handlers and sound commands are under review. New Game and a patched password transition to Ball Court worked, with RAM and sampled instruction contexts in analysis/r1. Took the Sun Key and encountered Tentacula. The artificial dispatcher test reached escape narration. No incoming redirect leads.

## Round 1 verification and physical counts

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Incomplete. 691 Static regions with evidence. 24177 code bytes and 237979 non-code bytes including the iNES header. 1181 natural and 3328 artificial sampled physical instruction starts, 3344 unique across both. Context and physical alias checks passed.

Physical bank | Code | Non-code | Classified | Unknown
---|---:|---:|---:|---:
Header | 0 | 16 | 16 | 0
0 | 6 | 8186 | 8192 | 0
1 | 1045 | 7147 | 8192 | 0
2 | 0 | 8192 | 8192 | 0
3 | 27 | 8165 | 8192 | 0
4 | 258 | 7934 | 8192 | 0
5 | 847 | 7344 | 8191 | 1
6 | 1724 | 6468 | 8192 | 0
7 | 1765 | 6427 | 8192 | 0
8 | 2031 | 6161 | 8192 | 0
9 | 3722 | 4467 | 8189 | 3
10 | 2256 | 5936 | 8192 | 0
11 | 27 | 8165 | 8192 | 0
12 | 0 | 8192 | 8192 | 0
13 | 27 | 8165 | 8192 | 0
14 | 0 | 8192 | 8192 | 0
15 | 119 | 8073 | 8192 | 0
16 | 0 | 8192 | 8192 | 0
17 | 27 | 8165 | 8192 | 0
18 | 0 | 8192 | 8192 | 0
19 | 27 | 8165 | 8192 | 0
20 | 0 | 8192 | 8192 | 0
21 | 27 | 8165 | 8192 | 0
22 | 0 | 8192 | 8192 | 0
23 | 27 | 8165 | 8192 | 0
24 | 0 | 8192 | 8192 | 0
25 | 27 | 8165 | 8192 | 0
26 | 0 | 8192 | 8192 | 0
27 | 27 | 8165 | 8192 | 0
28 | 6 | 8186 | 8192 | 0
29 | 2090 | 6102 | 8192 | 0
30 | 7410 | 782 | 8192 | 0
31 | 655 | 7537 | 8192 | 0

Unclassified file offsets are $0AAD4 and $1335B–$1335D inclusive. No redirect leads supplied. See [investigation](investigation.md) for the directory, handlers, data checks and unresolved entry contracts. [Scenarios](scenarios.json) includes routes, patch values, state, new sampled starts and evidence. Frame budgets completed in saved routes. Trace capacity zero intentionally discarded detail, aggregate drops zero. An early startup probe hit the default timeout and a pagination test was stopped. Saved experiments used the higher bounded timeout and stop paging at total. All sampled instructions agree with static classification. Natural Laboratory and Sound Test, artificial Well, field, Ball Court, Tentacula and ending visits added no conflicting code. No natural completion claim.

map.validate, map.save and map.export succeeded. [pass-001](pass-001-verification.json) validates maps/pass-001.json and confirms generated/pass-001 rebuilt byte-identically, SHA-256 ca5e923560757524879f28a3ed8ec3ecfeeebab3c981deb487fc3ec2ff59cbaa. No editorial review in this phase. [Toolkit issues](toolkit-issues.md) — no toolkit issues found.

## Round 1 — commentary in progress

Input pass-001. Four residual bytes, no lead IDs consumed or produced.

Fixed service batch edited and byte-identical. See commentary/progress.md for the ongoing lower page work. No map or scenario changes.
Field, scene and actor batch verified byte-identical. Remaining commentary in progress.
Action and audio batches rebuilt byte-identical. Menu and closing sequence work in progress.

## Round 1 commentary handoff — pass-001

Readability complete across 24,177 code bytes and 237,979 non-code bytes. Both unknown ranges have boundary notes, with classification unchanged at 262,156 / 262,160. [Source checks and examples](../commentary/progress.md), [reading copy](../commentary/reading-after.asm), [review](../commentary/review.json) and [redirect questions](../commentary/uncertainties.md). All 693 entries and 1,048 units reviewed. File $0AAD4 and $1335B–$1335D remain unknown. No lead IDs consumed. No new runtime evidence or map changes. [Final commentary verification](../commentary/verification.json) passed byte-identical, SHA-256 ca5e923560757524879f28a3ed8ec3ecfeeebab3c981deb487fc3ec2ff59cbaa. Editorial audit pending. No toolkit issues found. [Toolkit report](toolkit-issues.md).

Round 1 commentary correction. Rechecked the password symbol order and related packed fields. [Shift check](c1/check_packing.py) passed. Refreshed inventory, source locations and reading copy. [Byte-identical verification](../commentary/verification.json) passed for source SHA-256 a8fb47e95b4e4cb21a2bfe1c73942b1ab8d001d9f991c9645f15c3f287bc4c7b. No map changes. Editorial audit pending.

## Round 1 — redirect in progress

Input pass-001 and corrected commentary a8fb47e9. Coordinator checked password packing, synthetic script returns and video ring splits in the reading copy. Corrected quartet description now matches the rotate chain. No incoming lead IDs.

## Round 1 redirect handoff

Pass-001, corrected commentary a8fb47e9. Incomplete, 262156 / 262160 classified, 24177 code and 237979 non-code. No proposals, accepted bytes or ready IDs. [Rejection review](redirect/r01-tail/review.md) covers file $0AAD4 (bank 5, $AAC4) and $1335B–D (bank 9, $B34B–D). Additional artificial playback reached narration, THE END, partial staff roll and five responsive portrait selections. [Scenarios](scenarios.json) and [sample checks](redirect/r01-tail/samples.txt). No conflicting fetches. Internal state unchanged. Prior [byte-identical verification](../commentary/verification.json) stands. Editorial audit pending. No toolkit issues found. [Report](toolkit-issues.md).

Round 1 [post-redirect naming repair](../commentary/progress.md) preserves source lines. Byte-identical verification passed for current source SHA-256 d55c5362de29404864394ae30bf7f5f7806fcbf7f0fe9bb63f5e2333ed02723b. Reading copy and review names refreshed. No structural changes. Editorial audit left to the coordinator.

## Round 1 terminal handoff — incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Pass-001 remains the final checkpoint. Input and output for redirect r01-tail were the same [verified map](pass-001-verification.json). No lead IDs consumed or produced in any phase. [Leads](leads.json) has no actionable batch. The [plan](redirect/r01-tail/plan.md) and [rejection review](redirect/r01-tail/review.md) preserve the new comparisons and ending experiments. The progression checklist includes assisted boss and terminal states, partial credits and portrait control. Natural completion and full credits remain unverified.

Coordinator checked the [decoder walk](redirect/r01-tail/check.py), [results](redirect/r01-tail/bounds.txt) and surrounding source. An independent relative-branch check on all classified instructions found no target inside either gap. The five iterations in PrimeDirectionStrip balance the stack before the final jump. ShowDirectionMessage already returns. The eight comparison returns all have distinct conditional entries, so they do not demonstrate redundant epilogues. At file $0AAD4 a standalone return and a single datum remain indistinguishable. At $1335B–$1335D the glyph reader uses the following table without bias. Both directions of space conversion are inline. The other immediate returns of $20 are conditional border erasure and nametable selection. The location and constant suggest a possible helper but give no separate interface, and no pattern justifies a data prefix or any narrower split. Absence of a caller alone rules out neither role. Further forced execution would test only the chosen interpretation. No productive revised method identified.

Store and portable map validation passed. Frozen map and state match pass-001. [Editorial audit](../commentary/audit.json) passed on source d55c5362 after the final naming and review path corrections. All 693 entries and 1,048 units reviewed, [reading copy](../commentary/reading-after.asm) refreshed, [verification](../commentary/verification.json) byte-identical. [Editorial notes](../commentary/editorial-audit.md) and [uncertainties](../commentary/uncertainties.md) distinguish acceptance from classification. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Archive options preserve both additional redirect documents. No scratch Markdown to omit. No archive or publication performed.

## Round 2 disassembly handoff — pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Complete under the explicit user exception only. The [pass-001 internal backup](state-pass-001.json) matched the frozen map. Before writing, the unique physical complement including the header was exactly [[43732,1],[78683,3]] in decimal offset and length pairs, four bytes within the ten-byte limit. All 691 Static regions remain unchanged. Via map.annotate the user-authorized structural proof exception added two unlabeled Manual Data regions of unknown meaning. Confidence 0.5 records the unresolved code/data ambiguity. No structural proof or reachability is inferred from the choice.

- ID 692, file $0AAD4, bank 5, CPU $AAC4 in [4,5,30,31]. The preceding balanced tail jump and separate following entry leave an isolated RTS and a single datum plausible.
- ID 693, file $1335B–$1335D, bank 9, CPU $B34B–$B34D in [8,9,30,31]. Indexed glyph reads start at $B34E. An independent LDA #$20 / RTS helper and detached data remain plausible.

Reused the [rejection review](redirect/r01-tail/review.md) and [scenario history](scenarios.json). No [lead IDs](leads.json) consumed or produced, no new gameplay or research, no change to execution evidence. The 693 regions cover 24,177 code and 237,983 non-code bytes including the header.

Physical 8 KiB bank | Code | Non-code | Classified | Unknown
---|---:|---:|---:|---:
Header | 0 | 16 | 16 | 0
0 | 6 | 8186 | 8192 | 0
1 | 1045 | 7147 | 8192 | 0
2 | 0 | 8192 | 8192 | 0
3 | 27 | 8165 | 8192 | 0
4 | 258 | 7934 | 8192 | 0
5 | 847 | 7345 | 8192 | 0
6 | 1724 | 6468 | 8192 | 0
7 | 1765 | 6427 | 8192 | 0
8 | 2031 | 6161 | 8192 | 0
9 | 3722 | 4470 | 8192 | 0
10 | 2256 | 5936 | 8192 | 0
11 | 27 | 8165 | 8192 | 0
12 | 0 | 8192 | 8192 | 0
13 | 27 | 8165 | 8192 | 0
14 | 0 | 8192 | 8192 | 0
15 | 119 | 8073 | 8192 | 0
16 | 0 | 8192 | 8192 | 0
17 | 27 | 8165 | 8192 | 0
18 | 0 | 8192 | 8192 | 0
19 | 27 | 8165 | 8192 | 0
20 | 0 | 8192 | 8192 | 0
21 | 27 | 8165 | 8192 | 0
22 | 0 | 8192 | 8192 | 0
23 | 27 | 8165 | 8192 | 0
24 | 0 | 8192 | 8192 | 0
25 | 27 | 8165 | 8192 | 0
26 | 0 | 8192 | 8192 | 0
27 | 27 | 8165 | 8192 | 0
28 | 6 | 8186 | 8192 | 0
29 | 2090 | 6102 | 8192 | 0
30 | 7410 | 782 | 8192 | 0
31 | 655 | 7537 | 8192 | 0

Internal map.validate passed before and after annotation and on reload. map.save and map.export succeeded. Internal state, current export and [pass-002](../maps/pass-002.json) match. Portable validation and [generated/pass-002 verification](pass-002-verification.json) passed byte-identical against unchanged input SHA-256 ca5e923560757524879f28a3ed8ec3ecfeeebab3c981deb487fc3ec2ff59cbaa. Fresh source awaits commentary and editorial review. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 commentary handoff — pass-002

[Round one](round-1/commentary/) preserved intact. [Readability and examples](../commentary/progress.md) complete across all 693 entries and 1,048 units, including [both exceptions](../commentary/uncertainties.md). Manual Data records the user's choice for four ambiguous bytes of unknown meaning. No deferred ranges, new research or lead IDs. [Byte-identical verification](../commentary/verification.json) passed on game.asm SHA-256 d768bb6f035ad29cdc11ffa1401228c0ed2b9c800a88b586d12f5173ef1946e8. [Reading copy](../commentary/reading-after.asm) refreshed. Editorial audit pending. No toolkit issues found.

## Round 2 redirect closure — r02-closure

Pass-002, commentary d768bb6f. The [internal map](state.json) matches [pass-002](../maps/pass-002.json). Sorting all 693 regions by physical offset confirmed contiguous, nonoverlapping coverage of 262,160 bytes including the header. Unknown complement `[]`. Only the user's proof exception assigns Manual Data to `[[43732,1],[78683,3]]`. Meaning and code versus data remain unresolved for those four bytes.

Reused the [terminal review](redirect/r01-tail/review.md) and [scenarios](scenarios.json), including assisted ending and partial credits. No new research or reachability claims. Zero bytes proposed or accepted in redirect. No [leads](leads.json) added, updated or pending. Ready for coordinator audit.

## Round 2 terminal handoff — pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Of these, 262,156 have structural support. Only the explicit user exception at decimal offset/length pairs [[43732,1],[78683,3]] accounts for the remaining four Manual Data bytes. Their meaning and code versus data status are unproven. See [conclusions](investigation.md) and [prior rejection review](redirect/r01-tail/review.md). No new execution claims. No [lead IDs](leads.json) consumed or produced. Redirect closed on the same checkpoint.

The internal state and [current map](../maps/current.json) validated and match [pass-002](pass-002-verification.json) and the new frozen commentary inputs. The [strict audit](../commentary/audit.json) passed for all 693 regions and 1,048 units. [Fresh verification](../commentary/verification.json) matched the original ROM byte for byte on source d768bb6f. The [reading copy](../commentary/reading-after.asm), [editorial review](../commentary/editorial-audit.md) and [open meanings](../commentary/uncertainties.md) are current. No toolkit issues found in this pass. See [report](toolkit-issues.md).

[Archive selections](../archive-options.json) preserve the fallback, game profile, redirect plan and review, and historical commentary findings. The omitted copies are superseded generated instructions only. All prior files remain local. No archive, cleanup or publication performed.
