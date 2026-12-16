# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Coordinator — round 1 in progress

Current phase: disassembly. Separate worker: `/root/round1_disassembly`. Input checkpoint: initialized workspace, no classified map. Worker has established baseline and is collecting vector-root discovery and bounded calculation/exercise mode evidence; phase output checkpoint and counts remain pending. No commentary or redirect worker has started. Archive document-selection contract inspected in `/root/romatlas/scripts/archive.py`; additional final Markdown under analysis/commentary must be explicitly selected, scratch explicitly omitted (built-in selections/exclusions apply). Selection will be finalized at terminal handoff; no archive or cleanup authorized or executed.

## Disassembly round 1 — verified map, runtime follow-up finishing

ROM classification: 99.30% (24419 / 24592 bytes classified; 173 bytes unknown).

Checkpoint: maps/round1-disassembly.json; generated/round1-disassembly; analysis/round1-disassembly-verification.json confirms byte-identical rebuild. Internal map analysis/state.json, current export maps/current.json. Code 13,413; Data 2,814; CHR Image 8,192. PRG bank 0 (physical $0010-$200F): code 7,131, data 1,054, unknown 7. PRG bank 1 ($2010-$400F): code 6,282, data 1,744, unknown 166. Header 16 data; CHR 8,192 image.

Static vector graph reviewed at exact instruction boundaries (analysis/round1/code-review.json): 7 intervals, no overlaps; indirect dispatch JMP ($0002) physical $3186 remains barrier. IRQ vector $FFF0 lands in data; rejected its artificial discovery tail. Data inspected against indexed consumers/repeated record content. Remaining unknowns: $0696-$0698, $16D8-$16DB, $3426-$349C, $34B3-$34E1. These look like code but entry contracts need follow-up.

Normal title→Calculate A/B routes now confirmed active from played-a.png/played-b.png; first attempt was invalid due to NES input syntax mismatch. Exercise menu visited; arithmetic problem entry being checked. Toolkit issue NES-001 documented in analysis/toolkit-issues.md; no blockers. Snapshot routes durable. Further later-round/terminal transition RAM contracts unresolved for redirect.

## Round 1 disassembly completion

Outcome incomplete. ROM classification: 99.30% (24419 / 24592 bytes classified; 173 bytes unknown).

Natural active Calculate A/B and Exercise-menu states visited, movement/jump exercised; representative win/terminal calculation transition observed with explicitly artificial award-call shortcut. Full recipes, snapshots, pending Exercise result and deferred ten-problem terminal contract are in analysis/scenarios.json and analysis/gameplay.md. Static lead IDs R1-L01/02/03 cover exact residuals; R1-G01 tracks arithmetic progression. No evidence-backed structural annotation is inferred from reachability alone.

Execution aggregate: natural played session 1,309 unique physical instruction starts; artificial win session1,002; separate sessions, not additive and not classification coverage. Current-source readability/editorial audit remains for commentary. Checkpoint verified byte identical, map validated, input unchanged. One confirmed toolkit documentation/API-validation issue NES-001, zero suspected bugs/missing-feature entries, no blockers; see analysis/toolkit-issues.md. Handoff: analysis/handoff-disassembly-round1.md.

Final Exercise observation: natural menu→platform-only scene attempted with right selection and pause correction; digits/problem initialization unconfirmed even after bounded waits and up/left/B. Preserve attempt, defer selector/initialization RAM contract to redirect (R1-G01). No unsupported late-game/terminal claim. Full classified map remains verified unchanged. Local round1 evidence footprint46MiB, retained without cleanup as instructed.

## Coordinator — round 1 commentary started

Disassembly handoff accepted for phase sequencing: analysis/handoff-disassembly-round1.md; checkpoint maps/round1-disassembly.json, verification analysis/round1-disassembly-verification.json (byte-identical). ROM classification: 99.30% (24419 / 24592 bytes classified; 173 bytes unknown). Percentage explicitly printed to user before commentary. Consumed leads: none (initial pass); produced R1-L01, R1-L02, R1-L03, R1-G01. Current phase commentary, separate worker `/root/round1_commentary`, input same checkpoint and compact disassembly handoff. Output/readability/verification pending; redirect not started.

## Commentary round 1 — full current-source readability complete

Full source maintained in commentary/source/game.asm; 18/18 scaffold entries reviewed, 360 purpose/algorithm summaries, 1,034 control labels and 519 symbols/constants. No unread classified range or naming/comment backlog. Exact emitted code count 6,587 instructions / 13,413 bytes, separate from prior discovery-graph count. Data/CHR and unknown boundaries explained without structural changes.

Fresh verification byte-identical; commentary/verification.json source hash c2c596734ca3dc82b8d2b709efebf6503f0e2448780c61ec18d54e7efdccd725; reading-after.asm refreshed. Classification remains 99.30% (24419 / 24592; 173 unknown). Input/map/state hashes unchanged. Final editorial audit pending; no redirect/disassembly, toolkit changes, publishing/archive/cleanup.

Dispatcher/stack-contract and Exercise initialization questions in analysis/handoff-commentary-round1.md, semantic limits in commentary/uncertainties.md, scope/examples in analysis/commentary-round1/readability-assessment.md. Existing NES-001 only, no new toolkit issue/blocker. About 29 GiB free; prior evidence retained.

## Coordinator — round 1 redirect started

Commentary gate accepted: analysis/handoff-commentary-round1.md and analysis/commentary-round1/readability-assessment.md report full current-source coverage, 18/18 regions, no unread/naming backlog; refreshed reading and commentary/verification.json byte-identical source hash c2c596734ca3dc82b8d2b709efebf6503f0e2448780c61ec18d54e7efdccd725. Final editorial acceptance remains pending. Input/output structural checkpoint unchanged. Current phase redirect, separate worker `/root/round1_redirect`, compact commentary handoff and R1-L01/02/03, R1-G01 as input questions. Combined output leads or justified terminal review pending.

## Round 1 redirect underway (2026-12-04)
Attempt analysis/redirect/round1-contracts-20261204; map/state/source unchanged. All four residuals decoded and clipped to exact bounds. Coherent static BCD reducer and one-tile queue serializer contracts found; zero-mode composite entry supported. Isolated three-byte countdown helper still under review. Exercise phase-five initialization/result experiment underway; plan and frontier in attempt/plan.md. No new toolkit defect.

Round1 redirect completed with combined ready170-byte proposal, accepted0; exact map/source hashes unchanged. R1-L01/L02 and D6C8 component of L03 supported by independent control/data/stack contracts; C686 three-byte candidate remains localized unresolved. Successful artificial Exercise initialization47+26=73, multiplication2x3=6, division52/1, representative controls and accelerated ten-question exit-to-title recorded. See analysis/handoff-redirect-round1.md and attempt/gameplay-results.md. No new toolkit issues; existing NES-001 only;46MiB retained,29GiB free. No interrupted productive frontier; next phase independent disassembly review, not terminal exhaustion.

## Coordinator — round 2 disassembly started

Accepted productive redirect handoff analysis/handoff-redirect-round1.md, not terminal exhaustion: combined ready170-byte proposal with producer/consumer/stack evidence, C6863 bytes unresolved, representative Exercise modes and terminal exit explored. Other promising continuations assessed with reasons in handoff; no active research frontier. Current phase round2 disassembly, separate worker `/root/round2_disassembly`; input checkpoint round1-disassembly unchanged and leads R1-L01/L02/L03 plus R1-G01 findings. Independent acceptance and fresh checkpoint/counts pending.

## Round 2 disassembly — independent reviewed batch

ROM classification: 99.99% (24589 / 24592 bytes classified; 3 bytes unknown).

Accepted170 Static code bytes: R1-L01 signed-BCD reducer119; R1-L02 one-tile serializer47 under cursor0..58 normal-path precondition; R1-L03b sequential composite wrapper4. Independent review analysis/round2/review.md corrects redirect overflow premise: F305 restores Y AND X while L02 saves X only; no supported overflow-abort claim. Normal producer/consumer/control/stack agreement still independently supports its static code role. Natural reachability not claimed.

Only residual physical[$0696,$0699), CPU[$C686,$C689):3 bytes DEC39/RTS remain structurally ambiguous; independent narrow rejection review preserved. No arbitrary execution test would discriminate opaque bytes from isolated one-operation routine. Connected downstream structures are already classified. Reused successful representative artificial gameplay/terminal routes; no redundant experiment.

iNES header: 16 classified, 0 unknown (0..16).
PRG bank0: 8189 classified, 3 unknown (16..8208).
PRG bank1: 8192 classified, 0 unknown (8208..16400).
CHR bank0: 8192 classified, 0 unknown (16400..24592).

Fresh map.validate succeeded; round2-disassembly checkpoint byte_identical=true and ok=true. Map/state SHA256 4b375ca05c2255e9298f8c97d0f2097a4af53f3ca57389ea87a490ac7db01a7f; exact census analysis/round2/census.json. ROM unchanged. Prior readable commentary/source/game.asm preserved with hash c2c596734ca3dc82b8d2b709efebf6503f0e2448780c61ec18d54e7efdccd725; new170 bytes need commentary catch-up. No toolkit changes or new issues; existing NES-001 remains in analysis/toolkit-issues.md. Incomplete structural classification. Historical maps/source/evidence retained. Handoff analysis/handoff-disassembly-round2.md.

## Coordinator — round 2 commentary started

Disassembly handoff analysis/handoff-disassembly-round2.md accepted for sequencing; checkpoint round2-disassembly verification ok and byte-identical. ROM classification: 99.99% (24589 / 24592 bytes classified; 3 bytes unknown). Percentage explicitly printed before commentary. Consumed R1-L01/L02/L03b, retained C6863-byte uncertainty; L02 overflow premise corrected to bounded normal path. Current phase round2 commentary, separate worker `/root/round2_commentary`; prior full readability credit retained, new170-byte catch-up/current-source assessment pending.

## Coordinator — round 2 redirect started

Commentary handoff analysis/handoff-commentary-round2.md accepted:18 inventory entries/363 units, retained valid old review plus170 new bytes and corrected unwind dependency, no readability backlog. Fresh verification byte-identical, source8f78351dd58f0ce5ac9f959987cc56591be9f7f0924ad8a2fb185159b300e5c7; reading refreshed. Current phase round2 redirect, separate worker `/root/round2_redirect`; three-byte C686 ambiguity and current semantic questions supplied, terminal reasoning/rejection review or productive continuation pending. Final editorial acceptance remains pending.

## Round2 redirect — residual review complete, coordinator decision pending

Attempt analysis/redirect/round2-residual-review-20261204 combines timer semantics, exact terminal/entry boundaries, identical local DEC39/RTS tails and direct/alias/RTS-minus-one pointer alternatives. Exact sole residual remains physical[0696,0699), CPU[C686,C689), banks[0,1,0,1];24589/24592 classified99.99%. No ready proposal, proposed0/accepted0; no map/source/input changes. Mandatory compact rejection review and decisive primary-audit.json now available for coordinator inspection; favors plausible unreferenced helper but retains unknown because one-operation code versus opaque data remains materially ambiguous. Missing caller is not universal prerequisite; unsupported generic-data fallback rejected too. Independent actionable avenues and prior best-effort gameplay milestones reviewed; no useful remaining test identified, no unchanged replay. Frontier complete, no interrupted productive work.

Checkpoint/state/current hash4b375ca05c2255e9298f8c97d0f2097a4af53f3ca57389ea87a490ac7db01a7f and current readable source8f78351dd58f0ce5ac9f959987cc56591be9f7f0924ad8a2fb185159b300e5c7 freshly checked; existing byte-identical verification remains applicable. Readability complete, final editorial acceptance pending. No new toolkit issue; confirmed NES-001 only, no blocker. About29GiB free. See analysis/handoff-redirect-round2.md; terminal incomplete is proposed subject to independent coordinator reasoning review, not ROM completion.

## Coordinator — terminal-incomplete reasoning inspected; final editorial acceptance underway

Inspected round2 redirect rejection-review.md, primary-audit.json, frontier.md and decisive accepted source C609–C6EC/F48D. Combined timer identity/local matching tails/exact boundaries favor code but do not discriminate single DEC39/RTS island from opaque bytes. Scoped negative pointer/alias/RTS-minus-one checks do not prove data/deadness; no universal caller prerequisite imported. L02 uses independent stronger normal-path constraints. No corrected inference or concrete discriminating test found, and other avenues have justified reduced prospects. Accepted terminal-incomplete stopping rationale, not whole-ROM completion or blocking. Final source acceptance remains outstanding: separate `/root/final_editorial_acceptance` worker assigned targeted editorial checks/audit/fresh verification. Current structural checkpoint round2-disassembly unchanged; final archive document census pending.

## Coordinator — terminal handoff verified

Workflow outcome justified terminal INCOMPLETE, not blocked and not whole-ROM complete. ROM classification: 99.99% (24589 / 24592 bytes classified; 3 bytes unknown). Residual physical[0696,0699), CPU[C686,C689), banks[0,1,0,1]. Round2 redirect rejection rationale inspected against primary evidence; no ready lead/interrupted frontier or justified next discriminator remains. Final editorial acceptance passed18 entries/363 units, no readability backlog; fresh audit and independent byte-identical verification match current source02acbe9762c5f266c634e9d52843c3f2a525ebe76714506f09480f0cd9da03e2 and refreshed reading. Current store/map separately validated; input unchanged. Final checkpoint round2-disassembly. See analysis/terminal-handoff.md and analysis/coordinator-final-invariants.json.

Archive script document-selection contract inspected; archive-options.json selects all additional final/historical Markdown and omits only3 redundant prior instruction copies. analysis/archive-document-accounting.json accounts for every analysis/commentary Markdown path with zero unrecognized files. Final conclusions and phase/research handoffs selected. No archive/cleanup/publication/toolkit changes executed. All required coordinator workflow and terminal preparation work complete; structural classification explicitly remains incomplete.

## User-authorized residual fallback disassembly — 2026-12-04

ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).

This is annotation coverage under the explicit user-directed exception, not evidence-backed whole-ROM structural completion: 24589 bytes retain evidence-backed classification, and exactly3 bytes are Manual generic Data of unknown meaning. Exact before-census independently verified sole complement physical[0x0696,0x0699) = decimal offset1686 length3, CPU[C686,C689), mirror[8686,8689), effective PRG banks[0,1,0,1]; within the explicit at-most-10 residual-byte authorization. Applied through supported map.annotate with Manual provenance and explicit ambiguity/evidence limits. Prior reviews, timer semantics, pointer checks and terminal rejection remain valid and preserved; the fallback does not claim non-code evidence, a specific format, consumer, intended routine, or reachability. No repeated experiment or new structural inference.

Per-bank annotation classified/unknown: header16/0; PRG bank0 8192/0 (8189 evidence-backed +3 Manual fallback); PRG bank1 8192/0; CHR bank0 8192/0. Evidence-backed total remains24589/24592 (99.99%). Internal map validated, saved and exported; maps/current.json, analysis/state.json and maps/user-fallback-disassembly.json all SHA256 b8e84842070b3bccbb9d13da4f25dc69d3c8cf956c7fdf94a5ecc840dbc8048e. Fresh generated/user-fallback-disassembly checkpoint verification ok=true and byte_identical=true (analysis/user-fallback-disassembly-verification.json). Input hash unchanged. Exact before/after complement, supported API operations and invariants: analysis/user-fallback-disassembly/.

Commentary source preserved unchanged SHA256 02acbe9762c5f266c634e9d52843c3f2a525ebe76714506f09480f0cd9da03e2 for the separate commentary phase; prior editorial acceptance predates this map. No commentary, toolkit edit, archive, deletion, or publication performed. Existing NES-001 remains in analysis/toolkit-issues.md with workaround/no blocker; no new toolkit issues found. All historical evidence/checkpoints retained. Handoff: analysis/handoff-disassembly-user-fallback.md.

## User fallback reconciliation — 2026-12-04

Current-source readability complete across all 18 regions and 363 meaningful units. Compared every current map region to the prior frozen map: all 17 evidence-backed regions are identical; the sole added region is physical [1686,1689), Data/Manual under explicit user authorization. Preserved the entire prior commentary in analysis/round-user-fallback-commentary-20261204 before supported preparation. Transferred source prose/names and reviewed inventory by exact physical ranges; no code, views, labels, operands or consumer dependencies changed. Replaced only the two local boundary comment lines, preserving source line locations. Retained current generated mapping/layout/assets. No unread classified backlog or deferred readability ranges.

Opaque fallback source explains unresolved alternative-entry/code-versus-data meaning without inventing semantics. Updated uncertainties distinguish 24592 annotated bytes from 24589 evidence-backed bytes. Existing dispatch, queue-capacity, mixed-table and audio uncertainties remain; prior evidence/rejection history is preserved. Fresh supported verify PASS, byte-identical; reading copy refreshed and independently checked. Source SHA256 384ec85ae0585c4ae2333ad62d936881a91dcd70c5fe377724328bed0da41337. Full inventory/source-reference continuity checked. Final editorial audit remains pending for the separate acceptance phase; no audit invoked here.

## Final editorial acceptance after user fallback — 2026-12-04

Final review and strict supported audit PASS on current source SHA256 384ec85ae0585c4ae2333ad62d936881a91dcd70c5fe377724328bed0da41337. Independent fresh verify PASS byte-identically; refreshed reading contains exact current source. All 18 scaffold entries and 363 meaningful units remain reviewed with full prior credit; independently checked full-ROM partition, stable unit records/source links and sole two-line comment change. Targeted transition-boundary/dependency review found no additional editorial defect. No readability gaps or pending acceptance checks.

Annotation coverage 24592/24592 (100%); evidence-backed classification remains 24589 bytes. Physical [1686,1689) is Manual generic Data under user fallback, with unresolved meaning/code-versus-data ambiguity, not new evidence. Earlier incomplete/unknown statements above are historical prior-baseline records superseded by this fallback and acceptance. Human source review: commentary/editorial-audit.md. Durable current-source identities and gate results: analysis/final-editorial-user-fallback/acceptance-evidence.json. Prior final acceptance/reconciliation records preserved; pre-acceptance metadata saved separately. No new toolkit issues, toolkit/input/map edits, archive execution, deletion or publication.

## Coordinator — authorized fallback final handoff complete

Sequential fallback disassembly, full current-source commentary and independent final acceptance completed. Exact before complement [1686,1689) (3 bytes, below authorized10) received Data/Manual solely under explicit user-directed fallback; prior structural ambiguity remains unresolved. Annotation coverage100.00% (24592/24592;0 unclassified), evidence-backed24589/24592 (99.99%). Independent coordinator comparison confirms all17 prior regions unchanged. Internal state/current map validate; fresh FINAL checkpoint maps/final-user-fallback.json and generated/final-user-fallback verify byte-identically after editorial acceptance, report analysis/final-user-fallback-verification.json. Final source384ec85ae0585c4ae2333ad62d936881a91dcd70c5fe377724328bed0da41337:18 reviewed inventory entries/363 units, no readability backlog, strict supported audit PASS and separate fresh verify/read PASS. Updated baseline/manifest/inventory matches current map. See analysis/terminal-handoff.md and analysis/coordinator-final-invariants.json.

Original terminal handoff and prior invariant/accounting records preserved under analysis/user-fallback-coordinator; entire prior commentary preserved under analysis/round-user-fallback-commentary-20261204. No redirect research restarted. Archive contract re-inspected; archive-options.json includes explicit fallback record and retains final/historical conclusions, accounting for every analysis/commentary Markdown with zero unrecognized files. Only redundant prior instruction copies omitted from future retention; no archive executed. ROM unchanged, no toolkit edits/deletion/publication/cleanup. Existing NES-001 workaround remains, no other blocker. This completes the authorized workflow; it does not claim evidence-backed proof of the fallback bytes or full hardware/game compatibility.
