# Disassembly progress

Initial workspace note — Workspace initialized. Baseline and classification have not run.

## Round 1 • Disassembly started

Initialized input, no prior checkpoint or leads. Inspect and baseline pending.

## Round 1 disassembly • pass-001 • incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

| Physical 8 KiB bank | Code | Data incl. text/padding | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| 0 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 |
| 2 | 1291 | 6901 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 0 | 8192 | 0 |
| 5 | 0 | 8192 | 0 |
| 6 | 0 | 8192 | 0 |
| 7 | 0 | 8192 | 0 |
| 8 | 0 | 8192 | 0 |
| 9 | 0 | 8192 | 0 |
| 10 | 1747 | 6445 | 0 |
| 11 | 0 | 8192 | 0 |
| 12 | 0 | 8192 | 0 |
| 13 | 0 | 8192 | 0 |
| 14 | 7737 | 455 | 0 |
| 15 | 7775 | 415 | 2 |
| Total | 18550 | 112536 | 2 |

453 internal regions with evidence. No incoming leads. [Baseline](../maps/baseline.json) and [pass-001](../maps/pass-001.json) validated and rebuilt byte-identically with run.py. Map SHA256 7e1e513f09e6dba73a8777bbd7fbd88fe01c018d89af4ff40a5d93362d1db683. ROM SHA256 6837b1fecc615dd445ec5331a52d728da366c16255bfc6cd7f7d36278f1b50cf. Saved state.json and exported maps/current.json. Source review pending.

[Route](scenarios.json) covers title through point, practice, artificial game/set/match and both season results. [Sampled fetches](r1/finalcontexts.json) cover 2798 distinct physical opcode starts across natural and artificial inputs. Aggregate instruction keys include separate artificial entries. Zero detail capacity intentionally discarded 618998 instruction/control events, no aggregate drops. No claim of continuous coverage. See [ledger](investigation.md), [gameplay](gameplay.md) and [issues](toolkit-issues.md), no toolkit issues found.

Only physical $1F09F–$1F0A0 unknown, fixed $F08F–90. Redirect should test split references and overlapping entry feasibility. No additional easy gameplay target to distinguish these bytes.

### Round 1 amendment, pass-001b • structural classification complete

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

All earlier bank counts hold except bank 15 now has 7775 code, 417 data, 0 unknown. Total 18550 code, 112538 data including header and 454 annotated regions overall. No leads pending. [Verified checkpoint](pass-001b-verification.json) and [map](../maps/pass-001b.json) validated and rebuilt byte-identically. Commentary and final audit pending. [Toolkit report](toolkit-issues.md) unchanged, no toolkit issues found.

Reopened $1F09F–$1F0A0 via split immediate pointer, a form missed by direct reference scan. $ED31 loads X/Y = F0/8F and A = 15 hex before JSR EF29. That routine stores Y/X as little-endian pointer, scans to zero and centers characters in a 26-cell buffer. A space at fixed $F08F and terminator at $F090 satisfy both passes exactly, ending at the independent STA entry. Classified Static Text by [blank.py](r1/blank.py). No execution claim for this text.

The previous deferral of later courts was too narrow. [Extended route](r1/more/route) includes two-player name confirmation and an artificial pre-initialization shortcut to Wimbledon, both controllers moving during live play. [Venue](r1/more/wimbledon.png), [court](r1/more/screen.png), [execution](r1/more/finalcontexts.json). At frame 951 the score remained 0–0. A fresh three-frame window across frames 845–847 yielded 1868 physical opcode starts, 158 additional, 2956 combined. All within mapped code. 56214 discarded detail records with capacity zero, no aggregate drops. Retained prior provenance, including Static for code sampled only in this extension. See scenarios.json for buttons and budgets.

## Round 1 • Commentary underway

Input pass-001b, verified. No lead IDs consumed or pending. Full current source requires review.

### Round 1 • Commentary handoff

Pass-001b retained, no classification changes or new runs. [Progress](../commentary/progress.md) covers all 454 regions and 524 distinct reviewed units, including alternate entries, with no deferred ranges. [Source](../commentary/source/game.asm), [inventory](../commentary/review.json), [uncertainties](../commentary/uncertainties.md), [verification](../commentary/verification.json) and [refreshed reading copy](../commentary/reading-after.asm). Byte-identical SHA256 6837b1fecc615dd445ec5331a52d728da366c16255bfc6cd7f7d36278f1b50cf. No structural leads or pending source gaps. Final editorial audit pending. [Toolkit report](toolkit-issues.md) unchanged, no toolkit issues found.

## Round 1 • Redirect started

Input pass-001b with verified commentary, no pending IDs or structural gaps. Review remaining uncertainties against consumers.

## Round 1 redirect complete • pass-001b

[Static investigation](redirect/r1-contracts/result.md) extended channel validation through stream termination and pose pointers through alternate follow-through sequences and occupied pattern reads. Rechecked dispatch targets and sorted physical coverage. All 131088 bytes classified, zero unknown. No additional or updated lead IDs, no changes to map, source, routes or toolkit. No pending research. Final editorial acceptance remains.

## Round 1 • Terminal handoff, whole ROM complete

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Final checkpoint [pass-001b](pass-001b-verification.json) unchanged through commentary, redirect and acceptance. Coordinator checked contiguous evidence-bearing regions including 18550 code and 112538 non-code bytes, validated the store and portable map, and matched both to the frozen commentary inputs. [Lead ledger](leads.json) has no outstanding IDs. [Redirect](redirect/r1-contracts/result.md) resolved the alternate follow-through and noise termination questions without structural changes.

[Editorial review](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed for all 454 regions and 524 distinct units. The verified source hash matches the current assembly. The reading copy matches the source expansion and the linked ROM matched the original byte for byte. [Interpretation limits](../commentary/uncertainties.md) remain. Execution was sampled, including RAM-assisted outcomes and Wimbledon. See [replay guide](replay.md) and [scenarios](scenarios.json). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) preserve the redirect plan and conclusions and replay guide alongside default documents. All extra Markdown accounted for, no scratch Markdown omitted. Archive and publication were not run. At handoff 23 GiB free, analysis and commentary together under 6 MiB.
