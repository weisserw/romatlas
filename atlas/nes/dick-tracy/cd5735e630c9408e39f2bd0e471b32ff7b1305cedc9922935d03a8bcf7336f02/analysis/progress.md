# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 001 disassembly — active

Raw baseline established with `python3 run.py inspect` and `python3 run.py baseline`;
byte-identical rebuild verified (`maps/baseline.json`, `generated/baseline`). No
classification imported from baseline. Physical size 131088, mapper 2, 16 effective
8 KiB PRG banks, CHR RAM. Current live debugger session records bounded startup
and controller scenarios under `analysis/round-001/`; durable startup context roots,
summary, screenshot and `title.snapshot.json` are saved there. First 180-frame
request hit its 30000 ms wall budget at frame 82; state and aggregates preserved.
Capacity zero intentionally drops event detail, with aggregate_dropped=0.
Classification and fresh final checkpoint pending. Phase worker is continuing.

Observed batch saved to analysis/state.json: 3768 unique classified bytes from 1694 accepted instruction origins; no overlapping instruction boundaries. `map.validate` passed. Natural scenario reached opening transition at frame 744. Round 001 remains active; gameplay and static easy gains continue.

Active batch update: internal map validated/saved at 6770 classified bytes (5772
code, 998 data). Static branch closure added 1357 code bytes, inspected call-target
closure added 647. Generic uniform data runs, iNES header, hardware vectors and
safe combination table classified with separate static evidence. One branch candidate
at physical 0x1F8E3 overlaps an existing instruction and remains unaccepted.
Natural city driving confirmed at frame 963 (`current.ppm.png`); office/case briefing
captures precede it. Safe comparator reads RAM $030E-$0310 and caller stores case
selector in $064E; bounded later-case transition experiments are next.

Latest natural observed batch validated/saved: 11267 total classified bytes in 4558 regions. `scenarios.json` contains replay route through city walking, safe selection attempt and later/ending milestones. Static/observed metric separation remains in internal provenance and local artifacts.

## Round 001 disassembly — complete phase, ROM incomplete

ROM classification: 10.15% (13310 / 131088 bytes classified; 117778 bytes unknown).

| PRG 8 KiB bank | Code | Data | Classified | Unknown |
|---:|---:|---:|---:|---:|
| 0 | 703 | 0 | 703 | 7489 |
| 1 | 0 | 0 | 0 | 8192 |
| 2 | 0 | 0 | 0 | 8192 |
| 3 | 0 | 0 | 0 | 8192 |
| 4 | 0 | 0 | 0 | 8192 |
| 5 | 0 | 0 | 0 | 8192 |
| 6 | 0 | 0 | 0 | 8192 |
| 7 | 0 | 36 | 36 | 8156 |
| 8 | 0 | 170 | 170 | 8022 |
| 9 | 0 | 528 | 528 | 7664 |
| 10 | 0 | 48 | 48 | 8144 |
| 11 | 0 | 0 | 0 | 8192 |
| 12 | 1112 | 43 | 1155 | 7037 |
| 13 | 2090 | 0 | 2090 | 6102 |
| 14 | 4965 | 80 | 5045 | 3147 |
| 15 | 3442 | 77 | 3519 | 4673 |

Physical header: 16 classified Data bytes, separate from PRG banks above.

Internal `map.validate`, export and checkpoint validation passed. Fresh checkpoint `maps/round-001-disassembly.json` / `generated/round-001-disassembly` rebuilds byte-identically. ROM SHA256 remains cd5735e630c9408e39f2bd0e471b32ff7b1305cedc9922935d03a8bcf7336f02. Map SHA256 5463d5ae5539d50a67c4cc245ebc28ae0904178e928da6ce33722f09da28c40b.

Evidence: `analysis/round-001/natural-contexts.json` and `natural-observed-decoded.json` retain 4314 accepted natural instruction origins; separate artificial case5/ending roots in `artificial-contexts.json` and `artificial-observed-decoded.json` retain 1809 origins. These totals overlap and are not additive. No instruction-boundary overlaps among each observed set. `natural-summary.json` and final trace summaries report aggregate_dropped=0; capacity0 deliberately discards detail. Execution coverage is distinct from structural counts. Static provenance 4962 bytes; Observed provenance 8348 bytes; all accepted regions have nonempty evidence. Existing static regions were not upgraded merely because later observed.

Natural title, opening conversation, office/case-one briefing and city/walking visited. Artificial supported next-case transition produced case5 BANKS ALOT briefing; scene14 patch produced newspaper ending and GAME OVER. Exact RAM/PC edits, contexts, budgets, observations and clean snapshots are in scenarios.json; no natural ending/arrest claim. No interior verified. Safe-UI attempts were replaced by supported transition; do not repeat the same pending-title snapshot inputs.

Remaining unknown exact complement: `analysis/round-001/final-unknown.json`. Commentary should cover full classified source. Redirect leads L002/L003/L004/L005 have concrete next questions; no terminal exhaustion claim. Last static batch added540 bytes; unsupported bank-return continuations and game dispatch contracts need focused redirect research. No toolkit issues found; [persistent report](toolkit-issues.md).

## Round 001 commentary active
Input: maps/round-001-disassembly.json; frozen commentary baseline prepared byte-identically. Read all 5,429 compact instruction regions across banks 0,12,13,14,15 and all data evidence. Added 332 purpose boundaries and 242 hardware/RAM symbols. Source edits cover audio, object dispatch/movement/collision, renderer, map streaming, NMI/controller, scenes, text/font/decompression and bank selection. Coherent verification caught a name collision between an OAM padding routine and RAM flag; correcting it before review inventory finalization. Current frontier: semantic correction and symbol/build verification, then complete source inventory, refresh reading copy and handoff. No classified range intentionally deferred.

## Round 001 commentary completed

Input checkpoint maps/round-001-disassembly.json remains frozen and matches maps/current.json and commentary/baseline.json. Output checkpoint commentary/source/game.asm + symbols.inc; local build/assets preserved. Full current classified source read and explained: 5,429 instruction regions, 24 data regions, explicit unknown boundaries; 471 purpose/control/fragment labels, 242 hardware/RAM symbols, 495 reviewed units. The 5,614-entry review scaffold is preserved. No classified-source readability backlog remains. Fresh commentary verification byte-identical; reading-after.asm refreshed. Source hash 9946286171a207d80bb2d21b504bd51730ede3fa579605489db01814221a90be. Classification remains 13,310/131,088 bytes (10.15%); 117,778 unknown. Remaining semantic/structural questions: BIT/LDA overlap, natural location/arrest contracts, threshold-class meanings, spawn/scene parameters, generic asset roles and sixth safe record. See commentary/uncertainties.md and analysis/handoffs/round-001-commentary.md. Final editorial acceptance remains pending; no final audit run. No toolkit changes, publication, archive, deletion, cleanup or commits.

## Round 001 redirect active

Attempt `analysis/redirect/round-001-a/`; input map checkpoint SHA256 `5463d5ae5539d50a67c4cc245ebc28ae0904178e928da6ce33722f09da28c40b`. Classification unchanged at 13,310, exact unknown complement 117,778 bytes in 161 intervals saved to attempt `unknown-ledger.json`. Text consumer independently decoded all 161 length-indexed strings coherently; alphabet/length/payload proposal being developed. Current frontier: graphics/font descriptor contracts and boundaries, scene descriptor/callback paths, overlap representation and L004 location progression. Research only; phase remains active, no classification changes or exhaustion claim.

### Coordinator redirect resumption

Resumed the same unfinished round-001 redirect attempt with separate sequential
worker `redirect_resume`; no phase reset or concurrent phase writer. Worker reports
saved object graph refinement from 7,811 to 9,579 proposed bytes after explicit
tail-entry and bank-return contract review; classification remains unchanged.
Research frontier still productive: fixed-bank helper contracts, graphics stream
bounds, font/descriptor evidence and location continuation. No terminal assessment
accepted. Original graph artifacts retained alongside refined results.

Coordinator inspected `/root/romatlas/scripts/archive.py` document selection
contract (FINAL and archive(), especially lines 375–404). `archive-options.json`
explicitly preserves current phase handoffs and redirect refinement rationale;
no disposable Markdown identified so omissions remain empty. Recheck all Markdown
at terminal handoff because research remains active. No archive executed. Free
space about 30 GiB; no cleanup performed.

## Round 001 redirect completed — supported combined proposal ready

Resumed `analysis/redirect/round-001-a/` from saved frontier without repeating completed runtime experiments. Followed connected scene/object/state/helper graphs and independent text/screens/font, graphics/sprites, map/cell/attribute/spawn and audio avenues. Source/consumer/stack/format evidence now supports a combined proposal of **117,749 currently unknown bytes (15,580 Code, 102,169 Data)**. These are proposals only: accepted classification remains **13,310/131,088; unknown117,778**, with unchanged map hash5463d5ae5539d50a67c4cc245ebc28ae0904178e928da6ce33722f09da28c40b. ROM unchanged.

Independent review is next. Combined candidate audit has no Code/Data conflicts; only intentional BIT/LDA alternate-stream overlaps (L003). If all proposals were accepted,29 unknown bytes/13 sparse intervals would remain; this is neither acceptance nor terminal exhaustion. Exact accepted complement preserved in attempt unknown-ledger.json; hypothetical residuals and all code proposals in combined-proposal.json. Ready leads L003/L004/L005/L006/L007; prior histories retained.

Interior artificially visited as 5TH & B FLOPHOUSE; scenarios corrected to distinguish attempted input sequences from successful mechanics/exit, which identical screenshots do not establish. Static inference uses coherent field/consumer/control/stack contracts, including conditional return preconditions separately from natural use. All supporting graphs, negative results, scripts and local captures retained. No toolkit issues found; no toolkit edits, map/state/source changes, publication, archive, deletion, cleanup or commits. Handoff: analysis/handoffs/round-001-redirect.md.

## Round 002 disassembly — active

Coordinator inspected round-001 redirect handoff: connected and independent actionable avenues investigated; combined proposal ready, no terminal exhaustion asserted. Started separate sequential `round002_disassembly` worker with only its phase prompt and compact input handoff. Independent structural review/annotation, exact counts and fresh checkpoint verification pending. Input maps/round-001-disassembly.json SHA2565463d5ae5539d50a67c4cc245ebc28ae0904178e928da6ce33722f09da28c40b; accepted13310, unknown117778. Consumed ready lead batch L003/L004/L005/L006/L007 pending outcomes. Redirect handoff explicitly selected in archive-options.json.

## Round 002 disassembly active

Input checkpoint `5463d5ae5539d50a67c4cc245ebc28ae0904178e928da6ce33722f09da28c40b` preserved. Independent review saved in `analysis/round-002/review-notes.md`, `independent-review.json` and `independent-decoded.json`: 6,582 new instruction proposals re-decoded against primary ROM, 421 descriptor records/91 spawn origins checked, 33 map dimensions and cell-index constraints recomputed. Conditional return claims restricted to mechanical structural preconditions; unknown bank effects remain stops. L003 physical overlapping stream reviewed for one-covering-region representation with Static provenance, retaining observed-subrange evidence. Applying reviewed annotations in this same phase; checkpoint and final counts pending. No unchanged scenario replay; saved artificial interior fetches and earlier broad progression evidence reused with reachability limits intact.


## Round 002 disassembly completed — ROM incomplete

ROM classification: 99.98% (131066 / 131088 bytes classified; 22 bytes unknown).

| PRG 8 KiB bank | Code | Data | Classified | Unknown |
|---:|---:|---:|---:|---:|
| 0 | 753 | 7438 | 8191 | 1 |
| 1 | 0 | 8191 | 8191 | 1 |
| 2 | 0 | 8191 | 8191 | 1 |
| 3 | 0 | 8192 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 0 | 8188 | 8188 | 4 |
| 6 | 0 | 8191 | 8191 | 1 |
| 7 | 0 | 8190 | 8190 | 2 |
| 8 | 0 | 8191 | 8191 | 1 |
| 9 | 0 | 8190 | 8190 | 2 |
| 10 | 0 | 8191 | 8191 | 1 |
| 11 | 0 | 8192 | 8192 | 0 |
| 12 | 6297 | 1890 | 8187 | 5 |
| 13 | 7605 | 586 | 8191 | 1 |
| 14 | 6089 | 2102 | 8191 | 1 |
| 15 | 7148 | 1043 | 8191 | 1 |

Header: 16 classified Data bytes, separate from PRG. Code 27892, Data 103174; 12388 regions, all with evidence. Static/Observed byte provenance: {'Observed': 8808, 'Static': 122258}. These are structural totals; execution coverage is distinct.

Reviewed and accepted 117,756 new unique bytes (15,580 Code; 102,176 Data). All proposed new instructions independently re-decoded; additional seven-byte FF suffix at0x18009 accepted as generic Data after counted-spawn-end/bank-edge review; exact descriptor/spawn/map constraints and per-range review saved in `analysis/round-002/`. No Code/Data conflicts. L003 one-byte gain represented by extending old region1439 into the three-byte BIT; Static provenance for covering region preserves original observed LDA subrange in evidence and historical map. This conservatively moves two old bytes from Observed to Static grouping. Existing work preserved. Saved artificial interior fetches accepted with Observed provenance; no unchanged gameplay replay or natural-reachability upgrade. Prior case5/ending visits retained; successful interior mechanics and natural final arrest unresolved.

L003 verified structural alternate-stream representation. L004 verified saved artificial initializer/fetch evidence; movement/exit remains unresolved. L005 verified static non-code role/bounds, with generic Data limited to patterned/consumer-reviewed islands and no exclusive graphics object-boundary claim. L006 verified connected and static contracts with conditional return preconditions, not all-path/caller claims. L007 verified bank0 entry/envelope/pitch static batch. Each outcome appended to leads.json without discarding history.

`map.validate` passed; `analysis/state.json` saved and `maps/current.json` exported. Fresh checkpoint `maps/round-002-disassembly.json` / `generated/round-002-disassembly` byte-identical. Map SHA256 c8a9b1e0180e2e4a55cda842c68a8c795422fc0d614489606628bc3757f2b742. ROM SHA256 unchanged cd5735e630c9408e39f2bd0e471b32ff7b1305cedc9922935d03a8bcf7336f02. Exact 22-byte residual in 13 intervals: `analysis/round-002/final-unknown.json`. Sparse local entry/format ambiguities need independent redirect review after commentary; no terminal exhaustion claim. Full changed-source commentary pending; older commentary preserved. No toolkit issues found; [persistent report](toolkit-issues.md). No toolkit edits, publication, archive, deletion, cleanup or commits.

## Round 002 commentary — active

Coordinator inspected disassembly handoff, fresh verification report and current/checkpoint identity. Explicitly reported ROM classification99.98% (131066 /131088 classified;22 unknown) to user before commentary. Separate sequential `round002_commentary` worker started with only commentary phase prompt and compact disassembly handoff. Full changed/current-source readability, preservation and carry-forward of prior commentary, fresh byte-identical verification and reading copy pending. Final acceptance audit and residual redirect remain pending.

### Coordinator commentary migration check

Verified worker live and fresh commentary verification byte-identical after physical-range migration; full semantic/readability pass remains active, not a completed phase. Prior tree preserved at analysis/round-002/commentary-round-001. Archive options preserve its progress/uncertainties; duplicate AGENTS/prompt/workflow templates explicitly omitted as disposable copied instructions, not conclusions. No final acceptance or archive run.

### Coordinator current-source scope check

Live commentary worker reports all6582 newly classified instruction regions read and221 routine/control notes drafted in analysis/round-002/semantic-notes.tsv. Remaining work is application/reconciliation, data prose, inventory, fresh verification and reading copy; no phase handoff accepted. Document-selection review saved in analysis/archive-document-review.json:21 Markdown files accounted, no unrecognized paths at this intermediate point. Terminal recheck remains required.

### Coordinator semantic application check

Live commentary worker applied253 code/continuation notes,354 data notes,1015 routine/control labels and additional RAM/format symbols. First semantic batch verified byte-identical. Current frontier: duplicate label correction by physical identity, stale prior-round unknown-continuation comments, branch-name refinement, inventory/source-location refresh and remaining-gap checks. No readability handoff accepted; final verification/reading refresh still required.

## Round 002 commentary completed

Full current-source readability complete on map c8a9b1e0180e2e4a55cda842c68a8c795422fc0d614489606628bc3757f2b742. Prior entire commentary preserved at analysis/round-002/commentary-round-001 before fresh baseline; carried5,452 exact-boundary blocks/reviews and reconciled changed boundaries/dependencies. All12,010 Code regions/378 Data regions and13 unknown boundaries explained;375 equates;12,401 reviewed scaffold entries and1,129 semantic/boundary units. Actor/player/world control, NMI/map transfers, scenes/evidence/safe menus and data families covered. L003 uses one physical BIT emission plus four alternate LDA entry equates. Stale unclassified-continuation prose corrected; true repeated low-byte world-coordinate stores preserved. No classified-source backlog/deferred ranges.

Fresh verify byte-identical, reading-after.asm refreshed. Source game.asm SHA256575be59c09a4800498cf17aabe38c897f06164114b2a766cac2bdc052907b0a5; ROM/map unchanged. Classification remains131066/131088 with22 unknown bytes; independent redirect next. Remaining semantic limits in commentary/uncertainties.md; compact handoff analysis/handoffs/round-002-commentary.md. Final editorial audit remains pending for coordinator; no audit run. No toolkit/classification edits, publication, archive, deletion, cleanup or commits.

## Round 002 redirect — active

Coordinator inspected completed commentary handoff/scope and verification. All12401 review scaffold entries reviewed/source-linked; current hashes match byte-identical verification, reading copy refreshed. No classified readability backlog reported. Started separate sequential round002_redirect worker with only redirect prompt and compact commentary handoff. Input map c8a9b1e0180e2e4a55cda842c68a8c795422fc0d614489606628bc3757f2b742;131066 classified,22 unknown in13 intervals. Residual investigation and required rejection review pending; no terminal assessment accepted. Commentary handoff selected in archive-options. Final editorial acceptance remains pending.

### Coordinator gate correction — commentary reopened

Fresh coordinator review-path validation contradicted initial source-link claim:
all13,530 entry/unit references use source/game.asm:N while the toolkit audit
resolves names relative to commentary/source and requires game.asm:N. Source
hashes remain verified; this is review metadata, not fidelity or ROM classification.
Immediately interrupted newly started round002_redirect before accepting research,
returned concrete path correction to the same round002_commentary worker and
reopened its handoff gate. Prior active-redirect entry is superseded until corrected
review paths are verified. No final audit or terminal acceptance performed.

### Round 002 commentary coordinator gate correction completed

Same phase metadata continuation corrected source locations to commentary/source-relative game.asm:N and attached existing reviewed spanning units to every12,010 Code record. Distinct units remain1,129; repeated attachments12,406. Corrected physical BIT unit name versus internal alternate LDA entry. Preserved previous metadata locally; historical commentary untouched. All non-editorial audit predicates passed without audit invocation, plus exact current anchor checks for12,401 scaffold entries/1,129 units and25,936 source-location occurrences. Report analysis/round-002/commentary-metadata-validation.json. Fresh verify/read passed with unchanged source hashes. No source/classification/toolkit changes or pending metadata/readability gap. Corrected commentary handoff complete; final editorial status remains pending.

### Corrected commentary gate accepted; redirect resumed

Same commentary worker corrected source-root-relative review locations and
Code-entry unit attachments, preserved pre-correction metadata, and validated all
non-editorial audit predicates. Coordinator independently checked zero invalid
entry/unit references and all12010 Code entries have units; source matches fresh
byte-identical verification. Distinct semantic units1129, repeated attachments12406.
Corrected commentary handoff accepted; interrupted round002_redirect resumed from
its own frontier with unchanged source/map. Final editorial audit remains pending.

## Round 002 redirect active — corrected input premise

Attempt analysis/redirect/round-002-a; exact input map c8a9b1e0180e2e4a55cda842c68a8c795422fc0d614489606628bc3757f2b742 remains131066/131088 classified,22 unknown/13 intervals. Saved primary neighborhood ledger and encoded-reference audit. Original residual rejection was a broad sufficiency judgment; narrower per-bank FF-tail generic Data six-byte claim is under review, independent dimension endpoints/physical edges, no original fill-purpose claim. No classification/state/maps/source changes.

New decisive gameplay prerequisite: docs/protocol.md generic button/pressed parameters differ from NES buttons-array API; NES silently treats omitted buttons as empty. Prior interior scripts did not supply intended controls. T001 recorded with primary implementation and bounded calls; no toolkit edit. Corrected buttons=[right], port1 gives ControllerMask1 and player slot1 X49->53 over8 frames after supported artificial activation RAM046F=1/049C=3 (handler pointer84A1 index3=>9E2A); earlier save had inactive first two slots after object-clear. No natural entry claim. Connected jump/attack/exit test now active; no unchanged replay. Historical scene/fetch observations retained, earlier input negatives restricted. Phase remains active; no terminal exhaustion.

### Round002 redirect connected mechanics refinement

Corrected buttons-array test established ClubRitz container type30->23 through real contact; finite pickup delay/contact consumes actor and setsResourceModeThreeCount0665=50. Safe UI now waits actualSafeInputActive0771=FF; A4/release4 for patched selected digits7/215/47 stores correct triple, state1/timer27/next2(success), CaseIndex4. Earlier initialization/short-edge misses preserved, not combination rejections.

FinalClubRitz spawnrecord index36,type41,world0D44/0010 exposed by understood camera52/sub4/fine0 plus edge-only refresh: actual slot13type41 at36/224. Corrected prior inference: primary84A1 index41=$96CE hitresponse, unlike neighboringconversationactors. All wrong-premise contact tests preserved. ArtificialHitCount0676=12 producedSubstate073D=1. Finite animation shortcut056B=3/057A=1 ran actual four-frame wrap/25-tick branch and reachedscene9 visuallyINTERROGATE/ARREST; no actor/type/PC/scene injection for that transition. Controller arrest choice/result under review. Background tilemap stale after camera-only shortcut; all scenario/artificial limits explicit.8byte structural batch L008/L009 ready; accepted map/state/source unchanged. Phase active, no terminal exhaustion.

## Round 002 redirect completed — 8-byte supported batch ready

Accepted classification remains131066/131088 (22 unknown/13 intervals); map/current/state SHA256c8a9b1e0180e2e4a55cda842c68a8c795422fc0d614489606628bc3757f2b742 and ROM/source hashes unchanged. Attemptround-002-a independently reviews narrower physical bank tails and sprite-offset consumer: readyL0086FFbytes, L0092-bytefirstoffsetword. Proposed8StaticData,0Code; hypothetical14remaining, not acceptance or terminal exhaustion. Exact per-byte ledger and nonterminal rejection review preserve primary evidence, scope/competitors and narrower claim corrections. All12010Code regions checked for exact direct residual targets; dynamicindexed/split limits explicit.

Coherent corrected-input research completed artificial movement/jump, later8TH&C BANK/ClubRitz, container30->23/pickup0665=50, actual safe case5 acceptance, descriptor-selected final boss and supported damage/finite-animation->arrestsuccessMessageId62->ending. Final actual A dispatches13->14; settled arrest-terminal.png visibly newspaperTRACY BLASTS BIG BOY BEHIND BARS/CITY SAFE ONCE AGAIN/GAME OVER. No finalscene injection onthisroute; no natural/unassisted upgrade. Wrong type41=>9707 inference corrected toprimary96CE; earlier attempts retained with proper limits. T001 confirmsNESbuttons-array mismatch withgenericdocs; workaround used, no toolkit edits. Detailedcapturecapacity0,aggregate_dropped0. No additional residual fetch established; behavior evidence separate fromacceptedclassification.

Next independentdisassembly must review8bytebatch, followed byfullcommentary/redirect. Four stalecommentary summaries3557/11620/47593/50836 explicitlyflagged; no sourceedits. Finaleditorialacceptanceaudit remains coordinatorpending. Handoffanalysis/handoffs/round-002-redirect.md; no productivework interrupted. Disk29GiB free; attempt178MiB before finalcaptures, no cleanup/deletion/archive/publication/commits. State/source/assets/traces remainlocal.

## Round 003 disassembly — active

Coordinator inspected completed round002 redirect handoff, localized nonterminal
rejection review and definitive ending outcome; no productive work interrupted.
Separate sequential round003_disassembly worker started for independent L008/L009
review (8 Static Data bytes proposed). Accepted input map/state unchanged at131066
classified/22unknown, SHA256c8a9b1e0180e2e4a55cda842c68a8c795422fc0d614489606628bc3757f2b742.
All round002 redirect Markdown conclusions/plans/rejection/gameplay records and
handoff explicitly selected for preservation in archive-options. No archive run.
Final commentary repair/acceptance and terminal residual review remain pending.

## Round 003 disassembly completed — ROM incomplete

ROM classification: 99.99% (131074 / 131088 bytes classified; 14 bytes unknown).

| PRG 8 KiB bank | Code | Data | Classified | Unknown |
|---:|---:|---:|---:|---:|
| 0 | 753 | 7438 | 8191 | 1 |
| 1 | 0 | 8192 | 8192 | 0 |
| 2 | 0 | 8191 | 8191 | 1 |
| 3 | 0 | 8192 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 0 | 8191 | 8191 | 1 |
| 6 | 0 | 8191 | 8191 | 1 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 0 | 8191 | 8191 | 1 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 0 | 8191 | 8191 | 1 |
| 11 | 0 | 8192 | 8192 | 0 |
| 12 | 6297 | 1890 | 8187 | 5 |
| 13 | 7605 | 586 | 8191 | 1 |
| 14 | 6089 | 2102 | 8191 | 1 |
| 15 | 7148 | 1043 | 8191 | 1 |

Header:16 Static Data bytes. Exact unique counts/provenance and unknown complement: `analysis/round-003/counts.json`, `final-unknown.json`. All classified regions have evidence; execution coverage unchanged and separate. Accepted 8 Static Data bytes, no Code: L008 six FF tail bytes at400F/C00F/1000E(2)/1400E(2); L009 first sprite-relative-offset word atC008(2). Independent immutable descriptor recomputation, dimension endpoints, physical bank boundaries and fresh bounded consumer decodes: `independent-review.json`, `decode-cab0.json`, `decode-cc50.json`, `decode-dcd0.json`. No fill purpose, whole-table domain or natural selection assertion. Prior broader rejections do not apply to these narrower constraints.

Bounded local residual review retains14 bytes/13 intervals: bank prefixes do not discriminate singleton literals versus alternate entry; C00A04 lacks second-word extent; 183D0EA can be NOP entry or literal; 19236 two zeros lack the independent consumer present atC008; four isolated60 bytes lack supported routine contracts. Legal decoding and artificial arbitrary-PC runs would not discriminate. Primary ledger/neighbors and direct-reference audit from round002-a reused; no additional justified narrow slice. This is an easy-gain pass handoff, not terminal exhaustion; future redirect rejection review remains required. Corrected movement/jump/pickup/safe/final-arrest-to-ending scenarios reused without unchanged replay; no new execution claims.

map.validate passed; state saved/current exported. Accepted fresh checkpoint `maps/round-003-disassembly-accepted.json`, generated `generated/round-003-disassembly-accepted`, verification `analysis/round-003-disassembly-accepted-verification.json`: byte-identical. Map SHA25649b2e3ba39fb32c8798df0f47caf955b1f42f0e9917eed27b0be75b1e7bf8917. ROM unchanged. Initial map.annotate attempt with Data execution views rejected without mutation; removed unsupported views (contexts retained in primary review/proposal). An initial unchanged `round-003-disassembly` checkpoint was inadvertently run after that rejected attempt and is preserved as historical verification; the `-accepted` checkpoint is authoritative. No toolkit defect inferred from supported validation rejection.

Existing T001 input documentation/API mismatch persists; workaround documented in [toolkit-issues.md](toolkit-issues.md). No new toolkit issue, no edits/rebuild. Source/commentary untouched: next full commentary must integrate five new Data regions and correct four stale summaries at3557/11620/47593/50836. Prior maps/commentary/history preserved. No archive/publication/deletion/cleanup/commits. Disk29GiB free. Full readability and final editorial audit remain pending.

## Round 003 commentary — active

Coordinator inspected authoritative accepted checkpoint verification and handoff, checked current/checkpoint/ROM hashes and explicitly reported99.99% (131074 /131088 classified;14unknown) before commentary. Started separate sequential round003_commentary with only its phase prompt/compact handoff. Prior valid review should carry forward; full scope assessment,5newData notes,4known stale-summary repairs, corrected gameplay uncertainty notes and fresh verify/read/metadata gate pending. Final residual redirect and editorial acceptance remain pending.

## Round 003 commentary completed

Full current-source readability reconciled on accepted map49b2e3ba39fb32c8798df0f47caf955b1f42f0e9917eed27b0be75b1e7bf8917. Entire prior tree preserved analysis/round-003/commentary-round-002 before fresh baseline. Five new Data slices integrated, all unchanged Code/naming/review reused physically. Four requested plus twelve older stale partial-classification summaries repaired from bounded affected-path reads; inventory-wide gap/contradiction consistency checked. Corrected T001/artificial gameplay outcomes reflected; no natural/unassisted upgrade. All12406 scaffold entries reviewed,12010Code/383Data/13Unknown,1134distinct units,12413attachments. Exact source-root-relative paths, scaffold anchors and containing-unit anchors pass actual read-only audit metadata predicates except reserved final editorial status. Fresh verify/read byte-identical; authoritative hashes commentary/verification.json. No classified readability backlog; classification remains14unknown bytes. Handoff analysis/handoffs/round-003-commentary.md. Final editorial audit pending; no audit run. T001 persists, no new toolkit issue/edit or map/state/ROM changes. No archive/publication/deletion/cleanup/commits.

## Round 003 redirect — active

Coordinator inspected commentary handoff/metadata report and independently checked reviewed statuses/source paths/line bounds/Code units and current verified source hashes. No errors; full readability handoff accepted. Separate sequential round003_redirect started with only its phase prompt/compact handoff. Input49b2e3ba39fb32c8798df0f47caf955b1f42f0e9917eed27b0be75b1e7bf8917,131074classified14unknown13intervals. Required independent residual/rejection review and final editorial acceptance pending; no terminal conclusion accepted. Historical commentary result docs selected; duplicate archived instruction templates omitted explicitly.

## Round 003 redirect completed — incomplete; coordinator review required

Unique attempt analysis/redirect/round-003-a independently reassessed exact14-byte/13interval residual on accepted49b2e3ba39fb32c8798df0f47caf955b1f42f0e9917eed27b0be75b1e7bf8917;131074/131088 classified. New primary narrower C00A review follows actual graphics5 producer: sprite-set0, separate frame&3 adds within first offset, so four portrait frames do not prove second word. Joint IRQvectorC966/RTI makes9226/27 a concreteBRK/signature competitor resuming9228. Corrected priorA04C target description music->screenstream. Exact Code/views equal earlier12010-region referenceaudit, reused with indirect/indexed limits.67current source questioncomments assessed against accepted graphs; no new supported residual continuation.

Proposed0bytes/no ready leads. Compact terminal rejection review records exactclaims/evidence/actualnegative scope/combinedconstraints/competitors and actualdefer reasons: analysis/redirect/round-003-a/rejection-review.md; coordinator MUSTinspect beforeaccepting workflow stop. Exactcurrent ledger and preservationcheck saved; no productivework interrupted. This is incompleteROMclassification, notROMcompletion. Broad corrected artificial movement/jump/laterinterior/container/pickup/safe/finalarrest->ending evidence reused without replay; naturalroute/unassistedcombat remainsunverified. T001persists/workaround/no newtoolkitissue/edit. Fullcurrent readability complete; finaleditorialaudit pending. ROM/map/state/sourceunchanged, noarchive/publication/deletion/cleanup/commits. Handoffanalysis/handoffs/round-003-redirect.md; leads appendedempty-result pass and updatedL004summary preservinghistory.29GiBfree.

## Coordinator terminal rejection review — incomplete accepted

Inspected round003 redirect terminal rejection-review.md, handoff, current exact
primary-byte/source-neighborhood ledger for all13 intervals, checks.json,
sprite-second-offset-review.json, current actual EE2A/EE6A/CC50/CAB8 source, physical
IRQ vector0x2000E=66C9 and handler0x1C976=40, direct-reference audit limits and all67
source-question disposition groups. Primary residual bytes match unchanged ROM.
Portrait sprite-set0 versus frame&3 does not prove second offset; zero-pair BRK
signature/RTI and singleton NOP/RTS/prefix literal competitors remain material.
No universal caller prerequisite, whole-gap rejection or semantic-schema requirement
is inherited; accepted narrow FF/offset gains remain valid. No useful corrected
inference/discriminating test identified. Continuous investigation and required
coordinator rejection review support terminal INCOMPLETE workflow, not complete ROM.
Exact residual14bytes/13intervals, map49b2e3ba39fb32c8798df0f47caf955b1f42f0e9917eed27b0be75b1e7bf8917.

Final editorial acceptance requested from same commentary worker sequentially;
valid prior review reused, targeted remaining gap/contradiction check plus supported
audit/verification/reading refresh pending. Final terminal handoff and archive
Markdown-selection audit remain pending. No archive/cleanup/publication authorized.

## Round003 final editorial acceptance completed

Supported commentary.py audit succeeded with fresh byte-identical rebuild/read:12406reviewed scaffold entries,12413repeated attachments,1134distinct units. Final editorial notes reviewed; findings commentary/editorial-audit.md, handoff analysis/handoffs/round-003-editorial-acceptance.md. Final source game.asm fffbd6804a8f913c17938e6e464b64631d94f283d1af1b0cf31d57736604841f; symbols unchanged a3e96037840412b5645f4e5af95d80e02c36670fd12a44cebcb1d98196145ca3. Portrait selector/frame and zero-pair ambiguity clarified without classification edits. Final checkpoint -accepted/map49b2e3ba unchanged;131074/131088classified99.99%,14unknown; workflow remains INCOMPLETE. No deferred readability/editorial gate; no productive structural lead. T001 persists,no new issue/toolkit edit. No archive/cleanup/deletion/publication/commits.

## Terminal coordinator handoff — justified incomplete

ROM classification: **99.99% (131074 / 131088 bytes classified; 14 bytes unknown).**

Whole-ROM classification remains incomplete. The orchestration workflow has reached
its documented terminal incomplete handoff after continuous redirect investigation,
primary-evidence coordinator rejection review, full current-source commentary and
final supported editorial audit. No ready lead or useful corrected discriminating
method remains; no blocked work is presented as success. All phase workers finished.

Final checkpoint maps/round-003-disassembly-accepted.json/current/state hash
49b2e3ba39fb32c8798df0f47caf955b1f42f0e9917eed27b0be75b1e7bf8917;
exact14byte/13interval complement retained. Fresh store/map validation and byte-identical
editorial audit passed. Final source/reading and metadata are current. Verification:
analysis/coordinator-final-verification.json; requirement-by-requirement completion
audit: analysis/coordinator-completion-audit.json. Final handoff:
analysis/handoffs/terminal-incomplete.md. T001 persists with documented workaround.

Inspected archive.py contract and final Markdown selection:42 paths accounted,
26 additional final/historical documents preserved explicitly,6 duplicated historical
instruction templates omitted. No final conclusions or handoffs omitted. Options:
archive-options.json; review: analysis/archive-document-review.json. No archive,
publication, cleanup, deletion, toolkit modification or commit performed. ROM/source,
state/assets/traces and history remain local. Reopen only on justified changed
premises/new evidence or explicit reassessment; this does not declare ROM complete.
