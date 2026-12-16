# Investigation ledger

## Round 001 disassembly

- Baseline inspected and byte-identical verified. No prior classified state inherited.
- Vector discovery: validated physical vector table [131082,131088), fixed bank
  15 NMI/reset/IRQ JMP stubs; 107 candidates, no diagnostics or budget stop.
- Accepted observed contextual fetches from startup/Practice gameplay, retained RAM
  identities, and supplemented with bounded static traversal of supported entries.
  Exact instructions, contexts and static candidate pages are under round-001/.
- Header and separate CHR pattern storage classified from iNES layout; uniform $FF
  maximal PRG runs classified generic non-code after boundaries and code conflicts
  were inspected. Repeated non-$FF runs remain unknown where code is plausible.
- Natural Practice routes reached all five event systems. Hurdles movement/obstacle,
  hammer swing, swimming movement/oxygen, active fighting and rooftop run/jump
  captured. Detailed successful route files and milestone snapshots retained.
- Failed lead R001-MENU-PATCH: editing menu $009F before selection did not change
  selected event; ordinary menu cursor overwrites/inadequate contract suspected.
  Do not retry same patch without tracing cursor consumption.
- Failed lead R001-LATE-PATCH: changing $009C/$009D from restored hurdle announcement
  to [4,4] or [8,8] changed sprites but did not initialize distinct event backdrop.
  Not a valid event transition. Natural Practice selection succeeded instead.
- Ending remains unvisited. External first-place-Southside requirement is a
  hypothesis; supported season-result transition and score/state contract needed.
  Practice samples deliberately avoid claiming a season victory or final credits.

This is an ordinary easy-gain handoff, not terminal exhaustion. Concrete redirect
avenues include score/season transitions, dispatch selectors and visible non-code
formats in remaining PRG. Retain all older records and checkpoints.

Final round 001: ROM classification: 62.44% (163698 / 262160 bytes classified; 98462 bytes unknown).
Verified checkpoint pass-001 byte-identical. Encoded dialogue/directory batch added exact non-code ranges in PRG10/11 (text-evidence.json); all five event mechanics observed. Per-bank counts and residual complement linked in round-001-disassembly-handoff.md.

## Round 001 redirect r001-a

Connected and independent avenues investigated, producing one combined ready batch:36,108 proposed unique bytes, no classification edits. Sprite493-record/count-array extent proof, sound directory/payload/period/command consumers, corrected all14 inline sites,52 bankcall records,117 API stubs, dialogue/result/ending/actor paths and AI helper/patterns. Primary evidence, retained negative results, exact recipes and actual deferral reasons: analysis/redirect/r001-a/outcomes.md. Authoritative proposals and residual complement: proposed-code.json, proposed-data.json, unknown-ledger.json. See round-001-redirect-handoff.md. Not terminal exhaustion; independent disassembly review is next.


## Round 002 disassembly completed

ROM classification: 76.31% (200049 / 262160 bytes classified; 62111 bytes unknown).

Input pass-001:163,698 classified;98,462 unknown. Output pass-002:200,049 classified;62,111 unknown. Gain36,351 bytes (4,808 Code +31,543 Data). Incomplete; ordinary connected-batch handoff, not terminal exhaustion. Independent full instruction/bank audit, sprite ownership reconstruction, sound/dispatch/data consumer and boundary review: analysis/round-002/review.md. Localized rejected false BRK at PRG12$8695 and JSR$1516 at PRG3$BB4B; those four bytes are data. Additional bounded numeric lookup and selector payload119 bytes plus54 connected post-call instructions128 bytes. Result fixed-bank views keep lower slots null rather than arbitrary14/15.

| Bank | Classified | Code | Data | Unknown |
|---|---:|---:|---:|---:|
| Header | 16 | 0 | 16 | 0 |
| PRG00 | 8183 | 2354 | 5829 | 9 |
| PRG01 | 8192 | 0 | 8192 | 0 |
| PRG02 | 965 | 965 | 0 | 7227 |
| PRG03 | 2341 | 2135 | 206 | 5851 |
| PRG04 | 8192 | 0 | 8192 | 0 |
| PRG05 | 8192 | 0 | 8192 | 0 |
| PRG06 | 521 | 521 | 0 | 7671 |
| PRG07 | 1428 | 1337 | 91 | 6764 |
| PRG08 | 2145 | 2133 | 12 | 6047 |
| PRG09 | 3171 | 3158 | 13 | 5021 |
| PRG10 | 8192 | 3 | 8189 | 0 |
| PRG11 | 6016 | 905 | 5111 | 2176 |
| PRG12 | 2571 | 1962 | 609 | 5621 |
| PRG13 | 2043 | 1783 | 260 | 6149 |
| PRG14 | 3783 | 3712 | 71 | 4409 |
| PRG15 | 3026 | 2573 | 453 | 5166 |
| CHR00 | 8192 | 0 | 8192 | 0 |
| CHR01 | 8192 | 0 | 8192 | 0 |
| CHR02 | 8192 | 0 | 8192 | 0 |
| CHR03 | 8192 | 0 | 8192 | 0 |
| CHR04 | 8192 | 0 | 8192 | 0 |
| CHR05 | 8192 | 0 | 8192 | 0 |
| CHR06 | 8192 | 0 | 8192 | 0 |
| CHR07 | 8192 | 0 | 8192 | 0 |
| CHR08 | 8192 | 0 | 8192 | 0 |
| CHR09 | 8192 | 0 | 8192 | 0 |
| CHR10 | 8192 | 0 | 8192 | 0 |
| CHR11 | 8192 | 0 | 8192 | 0 |
| CHR12 | 8192 | 0 | 8192 | 0 |
| CHR13 | 8192 | 0 | 8192 | 0 |
| CHR14 | 8192 | 0 | 8192 | 0 |
| CHR15 | 8192 | 0 | 8192 | 0 |

Exact residuals: analysis/round-002/unknown-complement.json; metrics and unchanged-old-region/source/ROM verification in analysis/round-002/. R001-PRG-DATA/DISPATCH/SEASON supported structural claims verified; R002-RETURN-CONTEXT records concrete remaining return/bank-contract work. Saved natural Practice and artificial initialized town/result/ending/terminal routes reused; no redundant startup or new natural victory/interior/scoreboard claim.

Validation successful; maps/current.json equals maps/pass-002.json; fresh generated/pass-002 rebuild is byte-identical (analysis/pass-002-verification.json). Internal state analysis/state.json saved. Prior commentary/source and frozen references preserved exactly; next commentary must reconcile pass-002 additions before redirect. No toolkit issues found; analysis/toolkit-issues.md preserved. No toolkit edits, cleanup/deletion, archive or publication.


## Round003 disassembly completed

ROM classification: 99.99% (262142 / 262160 bytes classified; 18 bytes unknown).

Input pass-002:200049 classified,62111 unknown. Accepted62093 bytes:38962 Code (16550 instructions),23131 Data, all Static. Exact instruction/bank decode audit plus independent control/stack/consumer/extent review passed; no proposed instruction interior control edges or overlapping claims. Evidence: analysis/round-003/review.md, instruction-audit.json, control-integrity.json and analysis/redirect/r002-a/contracts.md. All prior regions, frozen/current commentary source and ROM preserved exactly. No new Observed or natural-reachability claim.

| Bank | Classified | Code | Data | Unknown |
|---|---:|---:|---:|---:|
| Header | 16 | 0 | 16 | 0 |
| PRG00 | 8192 | 2363 | 5829 | 0 |
| PRG01 | 8192 | 0 | 8192 | 0 |
| PRG02 | 8192 | 1745 | 6447 | 0 |
| PRG03 | 8192 | 3461 | 4731 | 0 |
| PRG04 | 8192 | 0 | 8192 | 0 |
| PRG05 | 8192 | 0 | 8192 | 0 |
| PRG06 | 8191 | 5801 | 2390 | 1 |
| PRG07 | 8192 | 6925 | 1267 | 0 |
| PRG08 | 8192 | 6620 | 1572 | 0 |
| PRG09 | 8191 | 7257 | 934 | 1 |
| PRG10 | 8192 | 3 | 8189 | 0 |
| PRG11 | 8189 | 2083 | 6106 | 3 |
| PRG12 | 8192 | 6508 | 1684 | 0 |
| PRG13 | 8192 | 6277 | 1915 | 0 |
| PRG14 | 8191 | 7222 | 969 | 1 |
| PRG15 | 8180 | 6238 | 1942 | 12 |
| CHR00 | 8192 | 0 | 8192 | 0 |
| CHR01 | 8192 | 0 | 8192 | 0 |
| CHR02 | 8192 | 0 | 8192 | 0 |
| CHR03 | 8192 | 0 | 8192 | 0 |
| CHR04 | 8192 | 0 | 8192 | 0 |
| CHR05 | 8192 | 0 | 8192 | 0 |
| CHR06 | 8192 | 0 | 8192 | 0 |
| CHR07 | 8192 | 0 | 8192 | 0 |
| CHR08 | 8192 | 0 | 8192 | 0 |
| CHR09 | 8192 | 0 | 8192 | 0 |
| CHR10 | 8192 | 0 | 8192 | 0 |
| CHR11 | 8192 | 0 | 8192 | 0 |
| CHR12 | 8192 | 0 | 8192 | 0 |
| CHR13 | 8192 | 0 | 8192 | 0 |
| CHR14 | 8192 | 0 | 8192 | 0 |
| CHR15 | 8192 | 0 | 8192 | 0 |

All four R002 leads verified for combined supported structural claims; R003-TINY-STRUCTURAL-REVIEW records exact remaining18 bytes in7 intervals. Unknown-complement.json preserves authoritative physical ranges. Three isolated RTS, three JMP stubs and increment/JMP tail lack discriminating independent entry/consumer structure; neighboring code/data bounds do not establish their role. Complete batch accepted with all sparse/inline/flag/context corrections preserved. This is an ordinary commentary/redirect handoff, incomplete, not terminal exhaustion.

Representative saved natural allfive Practice and artificial initialized town/result/ending/terminal scenarios reused; no redundant startup or natural season/staff-roll claim. State saved, map validated/exported, maps/current.json equals fresh maps/pass-003.json. Fresh generated/pass-003 rebuild byte-identical: analysis/pass-003-verification.json. Exact metrics, per-bank complement and preservation checks in analysis/round-003/. Current-source commentary now needs pass-003 reconciliation; prior commentary is unchanged. No toolkit issues found; analysis/toolkit-issues.md preserved. No toolkit edits, archive, deletion, cleanup, publication or commits.

## Round003 redirect correction

See analysis/redirect/r003-a/findings.md and primary irq-canonical-decodes.json. Prior FD46 rejection inherited a false claim that preceding instructions terminate: FD41 LDA#1/FD43 STA C000 fall through, explicitly reached by accepted FCEC BEQ/FCEE BMI. Exact130390/3 JMPFD1E is a ready Static Code proposal, not arbitrary decoded stub. Maps unchanged;18unknown currently, prospective15after acceptance. Other six residual intervals were independently localized against primary source/bytes/consumers and raw pointer matches; no new discriminating structure found. A931 scratch-pointer behavior and saved late-game/ending/terminal milestones assessed with actual deferral reasons. No terminal claim, unchanged-replay or gameplay brute force. Current readability complete; final audit pending. R003-TINY-STRUCTURAL-REVIEW updated ready; no toolkit issues found.


## Round004 disassembly completed — incomplete

ROM classification: 99.99% (262145 / 262160 bytes classified; 15 bytes unknown).

Input pass-003:262142classified/18unknown; output pass-004:262145classified/15unknown. Consumed R003-TINY-STRUCTURAL-REVIEW, accepted3 Static Code bytes at physical130390/3 CPUFD46 in[0,1,14,15]. Fresh primary branch/fallthrough/merge decodes independently correct prior terminating-predecessor premise; exact bounds and evidence in analysis/round-004/review.md. Connected path already classified. No new Observed or natural reachability claim, no gameplay replay.

| Bank | Classified | Code | Data | Unknown |
|---|---:|---:|---:|---:|
| Header | 16 | 0 | 16 | 0 |
| PRG00 | 8192 | 2363 | 5829 | 0 |
| PRG01 | 8192 | 0 | 8192 | 0 |
| PRG02 | 8192 | 1745 | 6447 | 0 |
| PRG03 | 8192 | 3461 | 4731 | 0 |
| PRG04 | 8192 | 0 | 8192 | 0 |
| PRG05 | 8192 | 0 | 8192 | 0 |
| PRG06 | 8191 | 5801 | 2390 | 1 |
| PRG07 | 8192 | 6925 | 1267 | 0 |
| PRG08 | 8192 | 6620 | 1572 | 0 |
| PRG09 | 8191 | 7257 | 934 | 1 |
| PRG10 | 8192 | 3 | 8189 | 0 |
| PRG11 | 8189 | 2083 | 6106 | 3 |
| PRG12 | 8192 | 6508 | 1684 | 0 |
| PRG13 | 8192 | 6277 | 1915 | 0 |
| PRG14 | 8191 | 7222 | 969 | 1 |
| PRG15 | 8183 | 6241 | 1942 | 9 |
| CHR00 | 8192 | 0 | 8192 | 0 |
| CHR01 | 8192 | 0 | 8192 | 0 |
| CHR02 | 8192 | 0 | 8192 | 0 |
| CHR03 | 8192 | 0 | 8192 | 0 |
| CHR04 | 8192 | 0 | 8192 | 0 |
| CHR05 | 8192 | 0 | 8192 | 0 |
| CHR06 | 8192 | 0 | 8192 | 0 |
| CHR07 | 8192 | 0 | 8192 | 0 |
| CHR08 | 8192 | 0 | 8192 | 0 |
| CHR09 | 8192 | 0 | 8192 | 0 |
| CHR10 | 8192 | 0 | 8192 | 0 |
| CHR11 | 8192 | 0 | 8192 | 0 |
| CHR12 | 8192 | 0 | 8192 | 0 |
| CHR13 | 8192 | 0 | 8192 | 0 |
| CHR14 | 8192 | 0 | 8192 | 0 |
| CHR15 | 8192 | 0 | 8192 | 0 |

Produced exact unknown complement53502/1,76321/1,96524/3,121004/1,123281/3,124471/6 (analysis/round-004/unknown-complement.json); remaining localized review reused from redirect/r003-a. No other ready lead produced; next phase full current-source commentary reconciliation then redirect. Input readability complete803/803frontier,2113scaffold,2199units; source unchanged this pass and new3bytes pending commentary. Final editorial audit pending. Execution coverage unchanged and separate.

All prior regions/provenance and ROM/source/symbols preserved. Saved analysis/state.json; supported portable maps/current.json validated and identical to maps/pass-004.json. Fresh generated/pass-004 rebuilt byte-identically (analysis/pass-004-verification.json). Preservation hashes and metrics in analysis/round-004/. No toolkit issues found; analysis/toolkit-issues.md preserved. No toolkit edits, cleanup/deletion, archive or publication.


## Round004 redirect r004-a

Checkpoint pass-004 unchanged:262145/262160classified(99.99%),15unknown across6intervals; proposed0,accepted0. Current-source readability complete2113scaffold/2200units,zero backlog; fresh commentary byte-identical verification/source hashes remain binding; final editorial audit pending. Resumed r003-a primary residual review after accepted FD46 correction; no experiment replay. Static contracts versus entry claims and generic-data alternatives separately reconsidered, especially E627 helper and B8FC record suffix. No ready lead or concrete revised useful test remains; compact rejection review awaits coordinator inspection, not automatic terminal acceptance. Exact bytes/neighbors/bank views, competing interpretations and scope of prior negative evidence: analysis/redirect/r004-a/rejection-review.md and unknown-ledger.json. Saved initialized office/terminal/return routes and captures inspected; no natural victory/staff-credit claim, shop/result remain attempted. Empty result recorded in leads.json. No toolkit issues found; ROM/map/state/source/configured binary preserved. No runtime mutations, classification, audit, cleanup/deletion,archive or publication. See analysis/round-004-redirect-handoff.md.
