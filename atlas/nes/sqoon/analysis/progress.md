# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 • disassembly active

Input initialized state, no checkpoint or ready leads. Baseline pending.

## Round 1 • disassembly pass-001 verified, incomplete

ROM classification: 99.99% (40973 / 40976 bytes classified; 3 bytes unknown).

| Physical bank | Code | Data incl. text/image | Classified | Unknown | Observed code bytes |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| PRG 0 | 7905 | 285 | 8190 | 2 | 4569 |
| PRG 1 | 6959 | 1232 | 8191 | 1 | 1494 |
| PRG 2 | 228 | 7964 | 8192 | 0 | 71 |
| PRG 3 | 3387 | 4805 | 8192 | 0 | 1659 |
| CHR 0 | 0 | 8192 | 8192 | 0 | 0 |
| Total | 18479 | 22494 | 40973 | 3 | 7793 |

All 579 regions carry evidence, 29 have labels. Full editorial work pending. Of 8456 decoded instructions, 3699 opcode offsets were observed in the [scenarios](scenarios.json). These span 6804 controller-only code bytes plus 989 additional patched-only code bytes. No ready leads in leads.json. [Investigation](investigation.md) describes the mode dispatch graph, static helpers, data boundaries and isolated unknowns at physical $144E, $16AC and $20ED.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both rebuilt byte-identically. Internal validation passed before state save and export, stock validation and independent cmp passed. [Checkpoint map](../maps/pass-001.json) SHA-256 357fff174106918b78b80fa8b8eb8f2697e2f79c77ea29f27e74c55df5454254. [Generated source](../generated/pass-001/game.asm). [Toolkit issues](toolkit-issues.md) records one nonblocking confirmed protocol discrepancy, NES-01. Use buttons arrays.

Next phase should review the entire current source. Redirect should examine the isolated returns in the context of the called $8323 stub and matching tail jumps elsewhere. Replaying phase shortcuts is unlikely to discriminate these bytes.

## Round 1 • commentary active

Input pass-001, no leads consumed or produced by disassembly. Full current-source review pending.

## Round 1 • commentary handoff

All pass-001 classified source reviewed and named. [Handoff and representative checks](../commentary/progress.md), [source](../commentary/source/game.asm), [refreshed reading copy](../commentary/reading-after.asm), [review inventory](../commentary/review.json) and [byte-identical verification](../commentary/verification.json). The 582 review records include 404 distinct physical units. No current readability backlog remains. Final editorial audit pending. Classification stays at 18,479 code, 22,494 data and three unknown bytes. No scenario or map changes. [Redirect question](../commentary/uncertainties.md) concerns physical $144E, $16AC and $20ED after unconditional transfers. No new toolkit findings beyond [NES-01](toolkit-issues.md).

## Round 1 • redirect active

Input pass-001 and verified commentary. No lead IDs changed in commentary. Coordinator checked OrbitActor through CounterRotate, ReadColumnCommand, DecodeSoundCommand and InterpretRepeat, and ClipMirroredFloor. Rechecked the repaired kind-six arithmetic and sprite clipping notes. Residual question in commentary/uncertainties.md.

## Round 1 • redirect r1-returns incomplete

Input [pass-001](pass-001-verification.json) and [verified commentary](../commentary/verification.json) unchanged. [Plan](redirect/r1-returns/plan.md), [rejection review and exact ledger](redirect/r1-returns/review.md), [control checks](redirect/r1-returns/results.txt) and [lead pass](leads.json). No added, updated or ready IDs, zero proposed and accepted bytes. Counts by bank and 579 evidence records unchanged from the table above. 18,479 code, 22,494 data, 3 unknown single bytes at physical $144E, $16AC and $20ED. Comparing all adjacent returns and tail jumps and testing alternative data and control paths leaves instruction versus non-code ambiguous. No justified retry remains for coordinator review unless a changed premise emerges.

[Two artificial phase 8 scenarios](scenarios.json) corrected the pickup interpretation and tested the timed structure, fifth hit, target depletion and return to the loop approach. They add 456 instruction starts within existing code. Combined trace coverage 4,155 starts / 8,748 bytes, including 6,804 controller-only bytes and 1,944 additional patched-only bytes. No map provenance edits. Current readability complete, final editorial audit pending. [Toolkit issues](toolkit-issues.md) records one confirmed nonblocking protocol bug NES-01, no suspected bugs or missing features, no new findings. Disk at handoff 20 GiB free, scratch 11 MiB.

## Final editorial acceptance • pass-001

[Audit](../commentary/audit.json) passed across 582 inventory records and 797 unit references to 404 distinct units. [Verification](../commentary/verification.json) is byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. [Handoff](../commentary/progress.md) records the redirect corrections. No source links shifted. No change to map, state, evidence or classification. Three unknown bytes remain at physical $144E, $16AC and $20ED. No new toolkit findings.

## Round 1 • coordinator terminal handoff, classification incomplete

ROM classification: 99.99% (40973 / 40976 bytes classified; 3 bytes unknown).

Final checkpoint pass-001. I reran the [control comparison](redirect/r1-returns/check.py) and reproduced [its output](redirect/r1-returns/results.txt). I accept the [rejection review](redirect/r1-returns/review.md). At physical $144E and $16AC the marker and sprite tails already restore their saved registers and return to the original caller. The two other sprite tails followed by $60 have explicit skip branches. At $20ED the loop exit branch lands on the preceding return. The other four adjacent return pairs have a second call or branch contract. A redundant closing instruction fits these bytes, but a one-byte remnant fits equally well. This comparison tests structural conventions independently of whether normal play reaches them. There is no consistent trailer, data record or independent stub contract. Forcing entry would confirm only opcode behavior. No supported revised test or ready lead remains. Reopen if independent evidence distinguishes those alternatives.

The phase-eight detour correction is reflected in the current reading copy. The separate RAM-assisted gate depletion and stream restoration runs support the loop route, without establishing uninterrupted victory or a credits screen. Prior per-bank counts stand. Redirect r1-returns produced no lead IDs. Internal store and portable map validation both passed. State, map, checkpoint and both frozen inputs match. Baseline, checkpoint and current source rebuilt byte-identically. Final source SHA-256 716d4d78734a6d1959df55ec0caad5dbe91a682e7c713d758b50e3210fabfecb matches both commentary reports. Checked the reading copy against source expansion. No pending editorial work. NES-01 remains nonblocking.

[Archive options](../archive-options.json) preserve the additional investigation plan and review. No other unrecognized Markdown or disposable documents found. Game title and US year checked in [gameplay](gameplay.md). Disk 20 GiB available, scratch 11 MiB. No archive, cleanup or publication performed.

## Round 2 • disassembly active

Resume pass-001 after r1-returns. Coordinator verified the internal complement [[5198,1],[5804,1],[8429,1]] and original ROM hash. User authorized a Manual generic Data exception only for these ambiguous bytes. No lead IDs or new gameplay research.

## Round 2 • pass-002 disassembly verified under user exception

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

Evidence alone accounts for 40,973 bytes (99.99%). The user explicitly waived structural proof only for the independently verified one-byte complement [[5198,1],[5804,1],[8429,1]]. Physical $144E, $16AC and $20ED each contain $60 after a tail jump or return. The [prior comparison](redirect/r1-returns/review.md) leaves a redundant RTS and a non-code remnant plausible. Meaning and reachability remain unknown. Three generic Data annotations via map.annotate carry Manual provenance and confidence 0.0 to indicate no structural proof. [Range ledger](investigation.md) records aliases and IDs.

| Bank | Evidence-backed code | Evidence-backed data | Manual data | Data total | Map unknown |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 16 | 0 |
| PRG 0 | 7905 | 285 | 2 | 287 | 0 |
| PRG 1 | 6959 | 1232 | 1 | 1233 | 0 |
| PRG 2 | 228 | 7964 | 0 | 7964 | 0 |
| PRG 3 | 3387 | 4805 | 0 | 4805 | 0 |
| CHR 0 | 0 | 8192 | 0 | 8192 | 0 |
| Total | 18479 | 22494 | 3 | 22497 | 0 |

Preserved [original state](pass-001-state.json) and confirmed all 579 earlier annotations unchanged. Now 582 regions, 29 labels. Reused [scenarios](scenarios.json) and r1-returns with 4,155 traced instruction starts covering 8,748 bytes (6,804 controller-only and 1,944 additional patched-only). No new research, experiments or [lead IDs](leads.json). Internal validation passed before and after edits. Saved state, exported current map and verified stock validation and [byte-identical rebuild](pass-002-verification.json). ROM SHA-256 unchanged. [Checkpoint map](../maps/pass-002.json) SHA-256 dfd12493b708d0261640796835a5392b4635ffd94a14b5340bb3cbff9803018b. [Generated assembly](../generated/pass-002/game.asm) adds only spacing and Manual Data comments before the three existing one-byte inclusions. Commentary handoff pending. [Toolkit issues](toolkit-issues.md) still lists one confirmed nonblocking bug NES-01, no suspected bugs or missing features. Disk 20 GiB free, scratch 11 MiB.

## Round 2 • commentary active

Input pass-002. Preserve round 1 commentary and reconcile the three Manual entries. No lead changes.

## Round 2 • commentary handoff and redirect active

Input and output pass-002. [Commentary](../commentary/progress.md) reconciled 582 regions and 797 unit references. The 404 distinct units cover 40,976 bytes without overlap. [Verified source](../commentary/verification.json) and [reading copy](../commentary/reading-after.asm) refreshed. Checked the three Manual inclusions, signed orbit arithmetic and update order, column fields, run and literal handling, sound command selectors and repeats, mirrored clipping and detour gates. Returned delivery rendering and pickup bounds for local clarification and rechecked them. No deferred readability work or lead IDs changed. Redirect is limited to closing the existing handoff under the user exception.

## Round 2 • redirect r2-closeout

[Pass-002](../maps/pass-002.json) matches internal state. Checked all 582 physical intervals for contiguous coverage of 40,976 bytes. Unknown complement `[]`. All 579 prior regions remain unchanged. The only additions are the three user-authorized Manual Data bytes at $144E, $16AC and $20ED. Evidence alone covers 40,973 bytes. The [control results](redirect/r1-returns/results.txt) and [rejection review](redirect/r1-returns/review.md) still leave redundant returns and non-code remnants plausible. Meaning and reachability remain unresolved.

Reused [scenarios](scenarios.json) and [verified commentary](../commentary/verification.json) without further research. [Lead pass](leads.json) added or updated no IDs, with zero ready leads and zero bytes proposed or accepted during redirect. Final editorial audit remains with the coordinator. No new toolkit findings. Disk 20 GiB free, scratch 11 MiB.

## Round 2 • coordinator terminal handoff under the authorized exception

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

Evidence supports 40,973 bytes (99.99%). Only [[5198,1],[5804,1],[8429,1]] were assigned Manual generic Data by explicit user authorization. The original distinction between a redundant RTS and a non-code remnant remains unresolved as recorded in [conclusions](investigation.md). No claim of observed execution for those bytes. No further [ready leads](leads.json) after r2-closeout.

The internal store, exported map, [pass-002](../maps/pass-002.json) and frozen commentary inputs match. Internal and portable validators passed. [Checkpoint](pass-002-verification.json) and [current commentary](../commentary/verification.json) rebuilt byte-identically against the original ROM. [Final editorial audit](../commentary/audit.json) passed. Verified all unit intersections, named links and the refreshed [reading copy](../commentary/reading-after.asm). Source SHA-256 87eb000ce5996bf29716d0dba17669c31cbddf746e9eb5b825a166383b78eb62. [Editorial handoff](../commentary/progress.md) and [uncertainties](../commentary/uncertainties.md) are current. [NES-01](toolkit-issues.md) remains the sole confirmed bug, nonblocking.

Checked scripts/archive.py selection rules. [Archive options](../archive-options.json) keep the fallback, redirect plan and review, and both historical commentary reports. Only the older copies of generated phase instructions are omitted. All additional Markdown is accounted for. Retained the [verified US game profile](gameplay.md). Disk 20 GiB free and scratch 11 MiB. No archive, publication or workspace cleanup performed.
