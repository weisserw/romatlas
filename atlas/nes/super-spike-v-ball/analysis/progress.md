# Disassembly progress

Initial state at workspace creation — Workspace initialized. Baseline and classification have not run.

## Pass 001 • structural disassembly

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

40,035 code bytes and 222,125 non-code. All 995 annotations carry structural evidence. 92 labels and no editorial comments yet. Observed covers 4,733 distinct ROM opcodes (9,796 bytes), including 3,500 from the natural sampled route (7,214 bytes). Remaining observed-only additions retain artificial provenance in evidence. Static classification does not establish use. No pending leads were supplied. D1-VECTORS, D1-PLAY, D1-WIN and D1-STRUCT verified for the bounded claims in [pass notes](d1/notes.md), with the original audio wait superseded. See [routes](scenarios.json) for patches, contexts and gains. No unknown ranges remain. Full source commentary and final editorial audit pending.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both byte-identical. Internal map.validate and stock validation passed. [Saved state](state.json), [frozen map](../maps/pass-001.json), [assembly](../generated/pass-001/game.asm). Map SHA-256 9d807e672c451a37271755863b246e0b188c25e80ffb51ac0d7c76cef401ee99. ROM SHA-256 48f3ebb95f2436b9ba9f50ab4fe9d3509409f38727a56e6e4f376ce2f03849f9. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

8 KiB banks in decimal. Counts split the instruction at pair 4 $9FFF across PRG 8 and 9 for physical accounting.

| Physical block | Code | Non-code | Classified | Unknown | Observed code |
|---|---:|---:|---:|---:|---:|
| iNES | 0 | 16 | 16 | 0 | 0 |
| PRG 00 | 2210 | 5982 | 8192 | 0 | 1471 |
| PRG 01 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 02 | 1215 | 6977 | 8192 | 0 | 291 |
| PRG 03 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 04 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 05 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 06 | 2898 | 5294 | 8192 | 0 | 106 |
| PRG 07 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 08 | 7163 | 1029 | 8192 | 0 | 80 |
| PRG 09 | 176 | 8016 | 8192 | 0 | 0 |
| PRG 10 | 1990 | 6202 | 8192 | 0 | 313 |
| PRG 11 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 12 | 6932 | 1260 | 8192 | 0 | 1463 |
| PRG 13 | 5620 | 2572 | 8192 | 0 | 1865 |
| PRG 14 | 6400 | 1792 | 8192 | 0 | 1608 |
| PRG 15 | 5431 | 2761 | 8192 | 0 | 2599 |
| CHR 00 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 | 0 |

## Round 1 commentary in progress

Input pass-001, no incoming lead IDs. Full source review pending.

## Round 1 • commentary handoff

[All pass-001 source reviewed](../commentary/progress.md), including every physical entry and linked [review fragments](../commentary/review.json). [Reading](../commentary/reading-after.asm) refreshed and [fresh verification](../commentary/verification.json) byte-identical. No deferred current-source ranges. Structural questions [C1-SERVER and C1-AUXILIARY](../commentary/uncertainties.md) concern possible code in pair four's data. Review both before structural acceptance. No changes to maps, state, ROM or execution evidence. Final audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Round 1 commentary output [reading and review](../commentary/progress.md) on pass-001. Byte-identical [verification](../commentary/verification.json), 995 reviewed regions. Coordinator checked tile dispatch, bounce, control assignment and partner selection, with count and partner explanations repaired. Produced C1-SERVER and C1-AUXILIARY for investigation.

## Round 1 redirect in progress

Input pass-001 and [commentary questions](../commentary/uncertainties.md). Assess conflicting data boundaries before accepting full coverage.

## Round 1 redirect • r1-structure

[Pass-001 review](redirect/r1-structure/result.md) and [leads](leads.json). Exact unknown complement empty. C1-SERVER and C1-AUXILIARY propose 61 + 27 existing data bytes as static code. R1-RECT proposes a specific split of 448 data bytes. All 17 ordinary ball phases skip three anomalous calls. No accepted changes or new execution. Reviewed alternate PRG paths and retained prior broad [progression](scenarios.json) through credits. No other supported corrective paths identified. Return combined batch for independent disassembly review. [Report](toolkit-issues.md) — no toolkit issues found.

## Round 2 disassembly in progress

Pass-001 input. Review C1-SERVER, C1-AUXILIARY and R1-RECT from r1-structure.

## Pass 002 • Round 2 disassembly

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Structural classification complete. 40,123 code and 222,037 non-code bytes, 1016 of 1016 regions with evidence and 114 labels. [Internal state](state.json) matches [pass-002](../maps/pass-002.json). Internal and stock validation passed. [Generated assembly](../generated/pass-002/game.asm) rebuilt [byte-identically](pass-002-verification.json). Map SHA-256 079ff26402f36759f83931dd85b1ee9a78fd25776d9090b3b230ef0f20f0cf4f.

Checked [three leads](leads.json) against the [redirect evidence](redirect/r1-structure/result.md), original ROM, independent decoding and pass-001 consumer source. [Boundary checks and map edits](d2/pass.py) affect only old regions 52, 56 and 97. [Coverage checks](d2/record.py) confirm unchanged neighbors. Ranges below are half-open physical offsets.

- C1-SERVER verified at $11A29–$11A66 in [8,9,14,15]. Partner selection uses triples through offset 21, excluding earlier starts. All branches join into four loads from six high-first position rows, whose depth centers correspond to the two cutoffs. RTS before those rows. 61 Static code bytes.
- C1-AUXILIARY verified at $1229B–$122B6 in [8,9,14,15]. Final group 1,2,3,10 needs its fourth byte for draws 7–15. The following balanced X/Y saves and restores surround two related offset-seven writes before RTS and a zero run. For X 0–3 the destinations alias $039B–039E and $97–9A. No assumed slot purpose. 27 Static code bytes. Split adjacent profile words, circuit triples, rows and weights, isolating three unreferenced zeros.
- R1-RECT verified at $1AD8D–$1AF4D in [12,13,14,15]. All 17 phase tuples skip replacement on $FF. Reject service linkage at $FF80/$FF83 given operand overlap and missing return contract. Type/frame readers and target strides delimit 20 six-byte boxes, three four-byte player rectangles and a four-byte ball rectangle via type $16. Four frame pointers alias $AEA1, the next directory. No extra box or universal index safety inferred. 448 Static data bytes refined.

No execution added. Reused [scenarios](scenarios.json) through both tournament conclusions, special opponent, defeat and credits, including artificial progression. 4,733 observed opcode starts covering 9,796 bytes, including 3,500 natural starts covering 7,214 bytes. Neither new routine has a demonstrated caller. Forced entry would assume the disputed boundary and unchanged replay has no specific selector to test. Revisit if a new caller, conflicting fetch or changed bank/index contract appears. No open structural leads. Full pass-002 commentary, redirect and editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

| Physical block | Code | Non-code | Classified | Unknown | Observed code |
|---|---:|---:|---:|---:|---:|
| iNES | 0 | 16 | 16 | 0 | 0 |
| PRG 00 | 2210 | 5982 | 8192 | 0 | 1471 |
| PRG 01 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 02 | 1215 | 6977 | 8192 | 0 | 291 |
| PRG 03 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 04 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 05 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 06 | 2898 | 5294 | 8192 | 0 | 106 |
| PRG 07 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 08 | 7224 | 968 | 8192 | 0 | 80 |
| PRG 09 | 203 | 7989 | 8192 | 0 | 0 |
| PRG 10 | 1990 | 6202 | 8192 | 0 | 313 |
| PRG 11 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 12 | 6932 | 1260 | 8192 | 0 | 1463 |
| PRG 13 | 5620 | 2572 | 8192 | 0 | 1865 |
| PRG 14 | 6400 | 1792 | 8192 | 0 | 1608 |
| PRG 15 | 5431 | 2761 | 8192 | 0 | 2599 |
| CHR 00 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 | 0 |

## Round 2 commentary in progress

Input pass-002 after three accepted leads. Preserve pass-001 commentary, carry forward valid review and update affected ranges.

## Round 2 commentary handoff

[Pass-002 review](../commentary/progress.md) complete across 1,016 entries. Carried 992 unchanged regions from [round one](round-1/commentary/progress.md), reviewed 24 replacements and updated dependent source. C1-SERVER, C1-AUXILIARY and R1-RECT incorporated. [Uncertainties](../commentary/uncertainties.md) include unconfirmed callers and conditional stores. No remaining reading ranges or new structural leads. [Verification](../commentary/verification.json) byte-identical and [reading](../commentary/reading-after.asm) refreshed. No execution changes. Redirect and final editorial acceptance pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Round 2 commentary gate accepted on pass-002. Coordinator checked LookupServerBand, WriteOffsetSeven, BuildHitBox and AlternateRebound against the changes and reused the first-round algorithm checks. [Verified source](../commentary/verification.json). No new lead IDs.

## Round 2 redirect in progress

Input pass-002 and [current handoff](../commentary/progress.md).

## Round 2 redirect • r2-context

[Pass-002 boundary and caller review](redirect/r2-context/result.md) checked sequential entry into data, alternate address construction and ending table indices. Deflection directory confirmed by the threshold reader and flag-preserving branch. Exact complement empty. Zero proposals, accepted changes or new execution. [Leads](leads.json) retain three verified outcomes. Broad progression through staff roll reused. Final editorial audit and verification pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Final editorial acceptance • pass-002

[Audit](../commentary/audit.json) passed with 1,016 reviewed regions and 1,616 fragments. [Verification](../commentary/verification.json) byte-identical and [reading](../commentary/reading-after.asm) refreshed. [Findings](../commentary/progress.md) cover TrialDeflection, decision tables, charge records and ending bounds. No pending editorial ranges. Unproved callers and unchecked indices remain [documented](../commentary/uncertainties.md). No map or state changes. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Terminal handoff • round 2 • pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Whole-ROM structural and editorial acceptance passed. The 40,123 code bytes include 9,796 observed bytes across natural and artificial runs. The other 222,037 ROM bytes are non-code. Rechecked physical continuity, evidence, execution views, current source hash, reading copy and all reviewed entries against the [audit](../commentary/audit.json). Both configured-binary validators passed on the internal store and portable map. They match the pass-002 checkpoint and frozen commentary inputs exactly. See [per-bank results above](#pass-002--round-2-disassembly), [leads](leads.json), [final redirect](redirect/r2-context/result.md), [commentary](../commentary/progress.md) and [remaining uncertainties](../commentary/uncertainties.md). No pending leads. No toolkit issues found.

Checked [archive options](../archive-options.json) against the document-selection rules. Seven additional documents preserve structural evidence, previous handoffs and both redirect plans and results. The three omitted files are identical copies of the commentary instructions in the saved first round. [Game metadata sources](gameplay.md) are recorded separately. No archive, publication or cleanup performed. No scratch directory present, about 20 GiB free.
