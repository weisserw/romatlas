# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 001 active observations
- Baseline byte-identical; mapper4 PRG16×8KiB, CHR256KiB.
- Reset F7C1 physical128977 initializes PPU/stack and writes mapper A001;
  static discovery conservatively stops there. Runtime contexts bypass this
  barrier with actual effective banks.
- NES-001 corrected input shape to buttons array. Debug shortcut succeeds after
  transition delay. Selector display increments with Right; compare immediate
  $4E near physical68400 suggests bound78, hypothesis pending consumer review.
- Stage00 opening house and mechanics;05 surfing;09 dialogue at Slate and Gravel;
 40 produced invalid-looking repeated tiles;77 quarry platform scene. Distinct
  selector values are test recipes, not proof of chronological stage order.
- Ending/boss route remains unresolved. Last-slot selection did not show ending;
  need selector-to-progression mapping rather than arbitrary RAM edits.

## Round 001 final disassembly checkpoint

ROM classification: 85.38% (335747 / 393232 bytes classified; 57485 bytes unknown).

Incomplete. Code/data separation remains unknown for the residual PRG bytes.

| Bank | Code | Data | Unknown |
|---|---:|---:|---:|
| header 0 | 0 | 16 | 0 |
| PRG 0 | 2138 | 0 | 6054 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 0 |
| PRG 3 | 0 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 0 |
| PRG 5 | 0 | 8192 | 0 |
| PRG 6 | 0 | 8192 | 0 |
| PRG 7 | 0 | 8192 | 0 |
| PRG 8 | 2417 | 14 | 5761 |
| PRG 9 | 2318 | 0 | 5874 |
| PRG 10 | 1181 | 0 | 7011 |
| PRG 11 | 0 | 0 | 8192 |
| PRG 12 | 155 | 0 | 8037 |
| PRG 13 | 417 | 98 | 7677 |
| PRG 14 | 3313 | 213 | 4666 |
| PRG 15 | 3871 | 108 | 4213 |
| CHR 0–31 (each) | 0 | 8192 | 0 |

Full per-bank including CHR counts: round-001/counts.json.

Final accepted batch:15810 code bytes (11775 Observed,4035 Static),722 regions
tracked in internal map; exact counts in round-001/counts.json are authoritative.
PRG banks1–7 generic non-code structures supported by repeated command, coordinate
and grid patterns; see asset-bank-inspection.json, with complete sampled boundary
record and reference/conflict checks. Specific layouts remain open, not unknown
classification. Header, CHR allocation and vectors are container/architecture data.

No initial leads existed;5 produced questions in leads.json. Connected static
closure stopped at7 indirect targets and mapper context barriers, after1823 new
static instruction starts reviewed with no BRK/unofficial artifacts. Residual
57485 bytes listed exactly in round-001/unknown.json. Broad gameplay via debug
selector visited multiple systems, but numeric stage order is uncertain. Boss and
ending remain unverified; last-slot and late-slot attempts yielded quarry/cave.

Verification: analysis/pass-001-final-verification.json confirms byte identity;
map.validate passed. Toolkit finding NES-001 has a working buttons-array workaround,
no blockers. No toolkit edits. This pass stops incomplete at bounded easy-gain
handoff, not a terminal rejection review. Next commentary should review all current
source; redirect should investigate the produced leads and strongest residuals.


## Round 002 disassembly complete — bounded easy-gain pass
ROM classification: 97.29% (382569 / 393232 bytes classified; 10663 bytes unknown).

Accepted29843 Code+11426 Data from independently reviewed redirect proposal; connected5553 additional generic Data bytes supported by positive full-interval patterns and consumer/boundary inspection. Total gain46822bytes; code total45653; data/other336916. Exact physical complement and per-bank counts: round-002/unknown.json and counts.json.

| Bank | Classified | Unknown |
|---|---:|---:|
| PRG 0 | 8117 | 75 |
| PRG 1 | 8192 | 0 |
| PRG 2 | 8192 | 0 |
| PRG 3 | 8192 | 0 |
| PRG 4 | 8192 | 0 |
| PRG 5 | 8192 | 0 |
| PRG 6 | 8192 | 0 |
| PRG 7 | 8192 | 0 |
| PRG 8 | 5559 | 2633 |
| PRG 9 | 7106 | 1086 |
| PRG 10 | 7684 | 508 |
| PRG 11 | 7679 | 513 |
| PRG 12 | 7393 | 799 |
| PRG 13 | 5765 | 2427 |
| PRG 14 | 7041 | 1151 |
| PRG 15 | 6721 | 1471 |
| Header | 16 | 0 |
| CHR0–31 each | 8192 | 0 |

Evidence: round-002/review.md independently reviews dispatch domains, stack/bank preconditions, metadata exclusion and sound/display roles; audit.json checks all14178 code views with fresh configured-binary decoding in430 runs, independent sound union coverage, physical identities and zero conflicts. easy-data-review.md details each connected fallback and competing lookahead interpretation. Six ready leads verified/accepted, RAM trampoline remains verified; histories preserved in leads.json. Two open research leads target local indirect-store/return/mapper and EB85/text/ending contracts; no unchanged failed replay.

Validated internal store saved analysis/state.json; exported maps/current.json. Fresh final checkpoint pass-002-accepted (earlier pass-002-final/pass-002-reviewed retained as intermediates) generates generated/pass-002-accepted and verifies byte_identical:true, exact report analysis/pass-002-accepted-verification.json. Source/ROM unchanged; full updated-current-source readability now pending commentary, old maintained commentary/source preserved.

Broad progression reviewed from durable scenarios: later systems, sports, bonus, dragon/Momma, volcano/cavern ending artificially visited. Natural boss health depletion and credits/final terminal screen remain unproved; further experiment needs a new source-supported condition. No unchanged gameplay replay. Remaining mixed gaps need specific returned mapper, indirect pointer/store or stack/inline-data contracts; accepted code does not require every selector naturally observed. This pass stops incomplete at bounded easy gains, not terminal methodological exhaustion.

Toolkit:1 confirmed NES-001,0 suspected,0 missing features,no blocker; see [toolkit-issues.md](toolkit-issues.md). No toolkit/input/source edits, publication/archive/cleanup. Compact handoff handoffs/round-002-disassembly.md.

## Round 002 redirect r002-a — ready coherent batch

7195 Code+1418 Data=8613 proposed Static bytes, accepted0; actual10663 unknown unchanged, hypothetical2050 if accepted. Completed finite scene/sports graphs, paired return/context and recursive finite-list conditions, accepted internal switchable roots, explicit supported transient bodies, bounded positive data and text-origin correction. Final3490 fresh-view audit passed. Credits now visited artificially using newly recovered wait/delay controls; natural depletion/final reset not asserted. Ready leads and histories in leads.json; primary findings, exact ledger/reviewable proposals and deferral reasons in redirect/r002-a, compact handoff handoffs/round-002-redirect.md. No terminal exhaustion; next independent disassembly reviews combined batch. Current source preserved, readability complete/editorial pending. Toolkit NES-001 unchanged, no blocker.


## Round003 disassembly complete — bounded easy gains

ROM classification: 99.81% (392502 / 393232 bytes classified; 730 bytes unknown).

Accepted7195 Code+1418 Data from complete independently reviewed r002-a batch; connected1320 additional Data bytes (70bounded parameter/pattern fragments1314bytes plus6ASCII bytes), all Static. Total gain9933bytes; total Code52848, Data/other339654. Exact44-range unknown complement: round-003/unknown.json; per-bank counts and unique coverage: round-003/counts.json.

| Bank | Classified | Unknown |
|---|---:|---:|
| PRG 0 | 8117 | 75 |
| PRG 1 | 8192 | 0 |
| PRG 2 | 8192 | 0 |
| PRG 3 | 8192 | 0 |
| PRG 4 | 8192 | 0 |
| PRG 5 | 8192 | 0 |
| PRG 6 | 8192 | 0 |
| PRG 7 | 8192 | 0 |
| PRG 8 | 8053 | 139 |
| PRG 9 | 7978 | 214 |
| PRG 10 | 8163 | 29 |
| PRG 11 | 8191 | 1 |
| PRG 12 | 8143 | 49 |
| PRG 13 | 8185 | 7 |
| PRG 14 | 8145 | 47 |
| PRG 15 | 8023 | 169 |
| Header | 16 | 0 |
| CHR0–31 each | 8192 | 0 |

Primary review round-003/review.md separately establishes finite scene/sports selector and parameter bounds; paired metadata/material/collision/text/sprite returns; effective transient10/11 and6/7 views; fixed all-value control proofs versus finite valid-list/text/stack and no-new-Start83D9 conditions. Every proposal stays Static; natural selection/termination is not asserted. Fresh consistency audit checked3490 execution views/3200physical starts in192runs without conflicts. easy-data-review.md retains exact bounded positive data/reference/neighbor inspection and mixed-tail exclusions. Final localized ASCII misako6-byte fragment has no asserted author/purpose.

All three ready R002 leads verified with histories preserved; new R003-RESIDUAL-CONTRACTS is open with narrowed methods for exact residuals. Remaining sound/inline-stack/returned-bank/display contracts and small mixed fragments go to redirect after commentary. No terminal exhaustion claim. Durable broad progression including reunion/joke/staff credits reused; no unchanged replay/emulator start. Natural boss depletion/final reset unresolved.

Recovery: shared scratch transport exposed two hidden phase servers consuming requests; successful responses initially split the batch. Intermediate pass-003-accepted is explicitly superseded/incomplete despite byte-identical rebuild; retained. Isolated phase-private round-003/rpc restored immutable pass002baseline and deterministically reapplied the batch. Final live map (all pages), saved state and export match exactly; previous classifications and every accepted byte/view preserved, final-audit.json passed. Original53393 and replacement50536 stopped130. See bridge-isolation.md; environmental transport ownership issue, no new toolkit defect. pass-003-final was coherent before final6-byte ASCII gain; final authoritative checkpoint is pass-003-verified, hashbcb907de6f1c15fdc245da5decc63cb22ed81e8be2eeb08ea06a88262f2f21e1, freshly validates/generates and byte_identical:true (analysis/pass-003-verified-verification.json).

Maintained commentary/source hashes unchanged; carry741 semantic entries/3194labels/1433reviewed records to new baseline before full current-source readability review. New code/data readability pending; final editorial audit pending. Input/toolkit unchanged, no publication/archive/cleanup/deletion. Toolkit1confirmed NES-001,0suspected,0missing features,no blocker; [toolkit-issues.md](toolkit-issues.md). Disk26GiB free; scratch checked small. Private server stopped at handoff.

## r003-a redirect — complete combined proposal, not terminal
Input pass003verified392502classified730unknown44ranges, current-source commentary complete. Corrected localized sound/F9, finite-dispatch return and CB7D/CBA2 bank/source-stack premises; independently combined helper semantic/sibling/control/boundary constraints and exact biased parameter domains. Proposed651Code+75Data=726bytes,0accepted; exact299-start30view fresh audit and44-range ledger in redirect/r003-a. Four isolatedRTS alternatives retained in isolated-return-review.md; no natural-use/exhaustion assertion. R003-RESIDUAL-CONTRACTS ready for independent disassembly; preserve named callback/map/palette/stack and code-alias/deferred-script caveats. Read-only processes closed; no runtime replay or map/source/ROM/toolkit edits.


## Round004 disassembly complete — supported residual batch

ROM classification: 100.00% (393228 / 393232 bytes classified; 4 bytes unknown).

Exact percentage99.99898278878626%; rounded100.00% does not mean completion. Accepted651 Code+75 Data=726 unique bytes, all Static, after independent primary consumer/semantic sibling/entry/control/stack/bank/bounds review in round-004/review.md. Total Code53499, Data/other339729. Fresh configured decoder checked299 instruction starts in30 exact views. Prior classifications and every prior/new Code view preserved; live/save/export equal, ROM and maintained source unchanged (round-004/audit.json). Current source commentary must carry864 semantic entries/3645labels/1495reviewed records and cover this new baseline; correction needed: actual CB7D saves source high/low before CBA2 restores them. No source regeneration in this phase.

| Bank | Classified | Unknown |
|---|---:|---:|
| PRG 0 | 8192 | 0 |
| PRG 1 | 8192 | 0 |
| PRG 2 | 8192 | 0 |
| PRG 3 | 8192 | 0 |
| PRG 4 | 8192 | 0 |
| PRG 5 | 8192 | 0 |
| PRG 6 | 8192 | 0 |
| PRG 7 | 8192 | 0 |
| PRG 8 | 8192 | 0 |
| PRG 9 | 8192 | 0 |
| PRG 10 | 8192 | 0 |
| PRG 11 | 8192 | 0 |
| PRG 12 | 8190 | 2 |
| PRG 13 | 8190 | 2 |
| PRG 14 | 8192 | 0 |
| PRG 15 | 8192 | 0 |
| Header | 16 | 0 |
| CHR0–31 each | 8192 | 0 |

R003-RESIDUAL-CONTRACTS verified full supported batch. Sound F9 RAM-record invariant, finite dispatch normal-return families and paired C839/CFD8 bank/source-stack contracts accepted with bounded valid game inputs.8A25 reads code alias8E76 without valid-stage assertion;93E9 stores deferred9389 script pointer without validating stream. Native callback conventional normal return/restored bank, prepared opcode0 only. No observed/natural reachability extension.

Four isolated60 bytes remain unknown: physical99892(bank12:8624),102891(bank12:91DB),107194(bank13:A2AA),107883(bank13:A55B). No supported no-op/data discriminator in bounded current-source/finite-consumer review. Existing alternatives review r003-a/isolated-return-review.md remains sound and localized. No connected easy gain omitted; broad progression checklist including artificially reached reunion/joke/credits reused without unchanged replay. Not terminal exhaustion: commentary then redirect must assess residuals and current evidence.

Saved state/export, map.validate success and unique checkpoint pass-004-verified validate/generate/verify byte_identical:true. Map SHA2565438c777c46cc932e0a18f606b8bfc1a8850db25bad015fe6a795cbcc9059edf; analysis/pass-004-verified-verification.json. Per-bank counts and exact unknowns round-004/counts.json/unknown.json. Incomplete classification and final editorial audit pending. Toolkit1confirmedNES-001,0suspected,0missing,no blocker; no new issues; [toolkit-issues.md](toolkit-issues.md). Configured direct owned subprocess exited0; no live server/emulator handles. Disk26GiB free, scratch48KiB; no cleanup/deletion/archive/publication or ROM/toolkit changes. Handoff handoffs/round-004-disassembly.md.


## r004-a redirect — terminal incomplete pending coordinator review
Current pass-004-verified393228/393232classified exact99.99898278878626%,4unknown; source readability complete895semantic3707labels1495records1053units, final editorial pending. Fresh bounded primary neighbors/finite consumers and code/data alternatives review in redirect/r004-a/rejection-review.md. Exact residual99892bank12:8624,102891bank12:91DB,107194bank13:A2AA,107883bank13:A55B, all60. Actual controller rawA55B means RTS destinationA55C; isolated return role remains ambiguous. Shared808C/80CF have independent finite family records; caller presence is not universal. No currently useful supported revised test/connected or independent continuation, zero proposed/accepted/ready. Terminal incomplete is workflow outcome, not completion/blocked. Coordinator must inspect primary artifacts and reasoning. Fresh configured map.validate ok, source/map/state/ROM unchanged; subprocess exited0, no runtime. Source stale3122 phrase reserved for coordinator editorial. Existing toolkit1confirmedNES-001,0suspected/0missing,no blocker/no newissue. No source regeneration/ROM/toolkit edits/cleanup/deletion/archive/publication.
