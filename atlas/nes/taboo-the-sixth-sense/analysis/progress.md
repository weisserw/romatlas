# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · Disassembly in progress

Input is the initialized workspace. No prior checkpoints or leads.

### Pass 001 · disassembly incomplete

ROM classification: 100.00% (65550 / 65552 bytes classified; 2 bytes unknown).

301 evidence-annotated regions. 11916 code and 53634 non-code bytes.
The rounded percentage hides unresolved physical offsets 0x24AB and 0x51B9.
Observed instruction spans cover 4954 bytes across 2315 starts. Natural
samples covered 2573 bytes and artificial samples 3598 with overlap.
Full-source editorial review pending. No incoming leads. [Investigation](investigation.md)
records the path and table evidence, uncertainty and redirect questions.
[Scenarios](scenarios.json) include a normal route through the first card,
then timer and spread shortcuts through the results and return to title.

| 8 KiB bank | Code | Other | Classified | Unknown | Observed |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| PRG 0 | 6657 | 1535 | 8192 | 0 | 3101 |
| PRG 1 | 4186 | 4005 | 8191 | 1 | 1359 |
| PRG 2 | 930 | 7261 | 8191 | 1 | 362 |
| PRG 3 | 143 | 8049 | 8192 | 0 | 132 |
| CHR 0 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 | 0 |

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json)
byte-identical. Internal map.validate passed, saved state.json, exported
[current](../maps/current.json), validated and rebuilt [checkpoint](../maps/pass-001.json)
SHA-256 0be1da8c0a7804ce6882426f8fc96c037ee3ccdf727e8be7d63716d5e55d7296.
[Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 1 · Commentary started

Input pass-001, no lead IDs consumed or produced. Coordinator confirmed both gaps and map digest. Review all classified ranges.

### Round 1 · Commentary handoff

All 303 entries reviewed, including both unknowns. No pending classified-source
ranges. [Review examples and scope](../commentary/progress.md) and
[redirect questions](../commentary/uncertainties.md). [Fresh rebuild](commentary1-verification.json)
matched input byte for byte and the reading copy was refreshed. Physical
0x24AB and 0x51B9 remain unknown. No map changes, lead IDs or new execution
claims. Final editorial acceptance pending. [Toolkit report](toolkit-issues.md)
records no toolkit issues found.

### Round 1 · Redirect started

Pass-001 and commentary1 verified. Coordinator checked the reading copy for pool construction, collision wrap and layout indexing, shuffle drift, spread poses and transition, rank placement, tree edges, bit alignment and cursor carry. No outstanding readability gap identified. Inputs are the two singleton questions in commentary/uncertainties.md. No lead IDs pending.

### Round 1 · Redirect handoff

Pass-001 plus commentary1, unchanged. [r01-tail](redirect/r01-tail/review.md)
tested every indirect vector offset, compared return paths and parsed all 26
art lists including clipping. [Lead history](leads.json) records an empty batch.
Incomplete pending coordinator review. Zero proposed or newly accepted bytes.
Physical 0x24AB and 0x51B9 remain unknown. Per-bank, annotation and execution
counts unchanged from pass-001. [Gameplay checklist](scenarios.json) reviewed
through results and title return. [Toolkit report](toolkit-issues.md) —
no toolkit issues found.

### Round 1 · Final editorial acceptance

[Editorial audit](../commentary/editorial-audit.md) passed for unchanged
pass-001 with timing and clipping comments corrected. [Fresh verification and
inventory](commentary1-audit.json) passed, reading copy refreshed. The local
[earlier listing](redirect/r01-tail/cited-source.asm) preserves the digest
used for redirect. Unknowns at 0x24AB and 0x51B9 remain. No map or execution
changes. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 1 · Terminal handoff, classification incomplete

ROM classification: 100.00% (65550 / 65552 bytes classified; 2 bytes unknown).

The coordinator accepts [r01-tail](redirect/r01-tail/review.md) after inspecting
the [test](redirect/r01-tail/audit.py), [results](redirect/r01-tail/audit.txt)
and the digit, sprite, motion and state dispatch paths. At physical 0x24AB
the jump back to FinishDateDigit already reaches a return. The four comparable
jump/return pairs each have an independent branch to the return. At 0x51B9
the preceding list's 40 four-byte entries finish before the terminator at
CPU $D1A8. The other 25 lists have no trailer. A stationary update already
selects $C809. All four dispatch bases exclude both gaps even across all 128
doubled offsets. These findings bound the claim to known paths. They cannot
distinguish an orphan return from a spacer at either location. Neither singleton
has an independent non-code pattern. No natural caller is required for a static
claim, but forcing a return would provide no structural discrimination.
No supported revised test or unvisited distinct milestone remains. No lead IDs
consumed or produced. [Lead history](leads.json) records the empty batch.

Final checkpoint [pass-001](../maps/pass-001.json) matches current map, state
and frozen commentary inputs. Both store and map validation passed. Independent
decoding confirmed 5,673 starts and exact agreement between observed starts
and the union of the two sampled routes. Per-bank counts above remain current.
[Source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm),
[editorial acceptance](../commentary/editorial-audit.md) and [byte-identical audit](../commentary/audit.json)
are current. The archive selection retains the redirect plan and review in
addition to standard final documents. No archive created. No toolkit issues found.

## Round 2 · Disassembly pass-002

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Classification complete under the user's two-byte exception. All 301 earlier
regions (65,550 evidence-backed bytes) are unchanged. The [prior state](pass-001-state.json)
matched pass-001 and the prior current map. Its exact physical complement was
`[[9387,1],[20921,1]]` (offset, length). The user authorized generic Data
of unknown meaning only for these ranges despite unresolved code versus data.
Two unlabeled `map.annotate` entries use Manual provenance and confidence 0.5
to reflect that ambiguity. All 303 regions have evidence notes.

- [0x24AB, 0x24AC) in PRG 1 aliases CPU $A49B after the jump to $A456.
- [0x51B9, 0x51BA) in PRG 2 aliases CPU $D1A9 after the list terminator at $D1A8.

Both aliases use MMC1 slots [0,1,2,3]. [Prior review](redirect/r01-tail/review.md)
could not distinguish an isolated return from a spacer at either byte. No new
reachability claim. Reused the exhausted [scenarios](scenarios.json) and
dispatch checks without new experiments. No [lead IDs](leads.json) pending,
consumed or produced. Execution coverage remains 2,315 observed starts
(4,954 bytes) across sampled natural and artificial routes.

| Physical unit | Code | Other | Classified | Unknown | Static | Observed | Manual |
|---|---:|---:|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 16 | 0 | 0 |
| PRG 0 | 6657 | 1535 | 8192 | 0 | 5091 | 3101 | 0 |
| PRG 1 | 4186 | 4006 | 8192 | 0 | 6832 | 1359 | 1 |
| PRG 2 | 930 | 7262 | 8192 | 0 | 7829 | 362 | 1 |
| PRG 3 | 143 | 8049 | 8192 | 0 | 8060 | 132 | 0 |
| CHR 0–3 each | 0 | 8192 | 8192 | 0 | 8192 | 0 | 0 |
| Total | 11916 | 53636 | 65552 | 0 | 60596 | 4954 | 2 |

Internal validation, save, export and checkpoint validation passed. [State](state.json),
[current](../maps/current.json) and [pass-002](../maps/pass-002.json) share SHA-256
`74ae3a4475fa6c083f79d384550fd33dca2669922df0d29ab0712c125e017ffc`.
[Fresh verification](pass-002-verification.json) confirmed a byte-identical rebuild.
[Toolkit report](toolkit-issues.md) — no toolkit issues found. Hand off pass-002
for current-source commentary and editorial review.

### Round 2 · Commentary and final editorial acceptance

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Preserved [Round 1](round-1/commentary/progress.md) before preparing pass-002.
All 303 regions and 347 fragments of 214 named units reviewed. No deferred
source ranges. [Examples and handoff](../commentary/progress.md) cover title
staging, form colors, sprite records, rank badges and bitstream traversal.
[Source](../commentary/source/game.asm) lines 5705–5710 and 8271–8276 retain
the Manual Data exception at physical 9387 and 20921. Meaning and code versus
data remain unresolved. No changes to execution claims, evidence or map.

[Editorial findings](../commentary/editorial-audit.md), [strict audit](../commentary/audit.json),
[fresh byte-identical rebuild](../commentary/verification.json) and refreshed
[reading copy](../commentary/reading-after.asm) complete for pass-002.
[Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 2 · Redirect closure

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

After commentary acceptance, checked [pass-002](../maps/pass-002.json) against
state and current map (same SHA-256 above). All 303 regions cover [0,65552)
without gaps or overlaps. Only the two user-authorized Manual Data bytes
were added to pass-001. Exact unknown complement `[]`.

The [prior review](redirect/r01-tail/review.md) still applies. The
[audit](redirect/r01-tail/audit.txt) and [source](../commentary/source/game.asm)
agree under MMC1 [0,1,2,3]. The digit jump bypasses physical 9387 ($A49B)
and the final sprite list ends before 20921 ($D1A9). No supported dispatch
targets either byte. These constraints still leave an isolated RTS or data
possible at each location. Meaning remains unknown. No new experiments or
reachability claims. Redirect proposed and accepted zero additional bytes.
No [actionable leads](leads.json) remain. Ready for coordinator verification.

### Round 2 · Coordinator terminal handoff

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Accepted [pass-002](../maps/pass-002.json) under the user exception. Structural
evidence covers 65,550 bytes. Manual Data covers only `[[9387,1],[20921,1]]`.
The [conclusions](investigation.md) retain both competing interpretations.
No lead IDs consumed or produced in Round 2. The [r02-closure record](leads.json)
closes redirect without further experiments.

Store and portable map validation passed. Verified the current and frozen inputs
against the checkpoint and the original ROM digest against workspace.json.
The [checkpoint](pass-002-verification.json) and [final strict audit](../commentary/audit.json)
both rebuilt byte-identically. The 347 reviewed fragments partition all 303
regions with no gaps or overlap. All 214 names appear in the [reading copy](../commentary/reading-after.asm).
Checked how the digit path rejoins its exit, how clipping and optional fields
advance the sprite cursor, how ten shifts the rank badge, and how tree edges
consume bits and carry across pages. No pending source work.

[Archive options](../archive-options.json) account for all additional Markdown
under the toolkit selection rules. Prior findings and redirect documents are
selected. Only duplicated phase instructions are omitted. [Game profile check](gameplay.md)
and fallback record complete. No archive, cleanup or publication performed.
[Toolkit report](toolkit-issues.md) — no toolkit issues found.
