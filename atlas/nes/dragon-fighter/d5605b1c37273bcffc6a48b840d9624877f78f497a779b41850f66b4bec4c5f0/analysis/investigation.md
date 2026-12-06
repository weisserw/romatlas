# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 001 active findings

Natural stage1 established; initialized artificial transitions verified stage2
(mode5/$21=1), stage3 (mode6/$21=2) and stage4 (mode7/$21=3), with jump/sword inputs.
Snapshots/screens/coverage artifacts under analysis/round-001; scenarios.json holds
reproducible recipe. Mode selector uses inline return-address dispatch C7D2/C7E8,
not a raw level ordinal. Source stage-init-decode.json establishes the initializer
contracts, and post-edit execution/state/frame confirms actual visits.

Initial annotated checkpoint pass-001-initial is byte-identical. Static startup
candidate review: 926 distinct instruction roots/1971 bytes in saved candidate page,
no competing overlapping instructions or suspicious unofficial/BRK/KIL encodings.
876 bytes were new beyond stage1 observed set; retained Static provenance because
candidate derivation uses context graph rather than per-byte accepted-fetch claims.

Promising connected work: normal stage/Boss transitions and mode8/9/10 initialized
scenes; support static call-target closure from actually decoded JSRs without
assuming post-call banks or decoding return-address inline data. Uniform non-code
runs inspected in uniform-runs.json (88 exact maximal runs >=32 bytes, 22083 bytes,
no current classified overlap); not yet annotated pending reference/boundary review.

### Later-stage and terminal contract refinement

Mode9 initial gold cliff required another240 ordinary frames (right+B) to reach
forced dragon flight; actual transformed dragon shown in final-stage-flight.png,
mode9 substate4, $21=5. The isolated Up+A experiment on mode8 snapshot did not visibly
transform; it only supports the fetched paths, not successful transformation.

Boss1 shortcut: restoring stage1-play then $12=$17 and12 traced +120 untraced +12
B traced frames enters mode4 substate4 but no visible guardian. Source CD2A comparison
and state transition are confirmed; enemy/entity cursor setup remains missing.
This failure rejects the sufficiency of world-page patch alone, not a boss structural
role or the reachability of natural boss gameplay.

Mode10 initializer produced viewer-like tile screen, not ending. Local source9197
shows D-pad/A/B interactive pointer/value control; keep the executed code, reject
only the hypothesis that mode10 is a terminal ending initializer.

Exact final-stage continuation CD1F sets $02=$18/$03=0/$09=0 (artifact
ending-transition-confirmed.json). Matching mode24 shortcut successfully enters an
ending landscape cinematic; mode24.png. Advancing600 ordinary frames reaches
substate10 with blank transition frame; ending-1 snapshot preserves it. Continuing
one bounded600-frame batch to seek credits rather than arbitrarily forcing states.

Inline dispatch tables now classified specifically as Data (Game_Mode_Dispatch,
Stage1_State_Dispatch through Stage6_State_Dispatch): exact starts immediately after
JSR C7D2; endpoints are next established dispatcher/routine boundaries; all words
consistent with the consumer and finite mode/state handlers. Pointer targets are
supported control entry contracts, not fetch claims. Annotation evidence distinguishes
this from generic standalone pointer-value hypotheses.

## Round001 completed handoff

ROM classification: 62.95% (165020 / 262160 bytes classified; 97140 bytes unknown).

Final checkpoint maps/pass-001.json, generated/pass-001/game.asm and
analysis/pass-001-verification.json: map validation passed, ok=true,
byte_identical=true. Input identity unchanged. All in-progress notes above are
historical and superseded; final stage table22bytes correction is committed.
667 evidence/comment-bearing regions,42labels. Editorial/readability audit remains
for commentary. Preserved fetch union4302 physical opcode starts/8707instruction
bytes; this includes artificial states and is separate from classification.

Verified/negative lead outcomes and scoped retry instructions: analysis/leads.json.
Ending reached landscape/castle/sunrise then STAFF (mode24 sub22). Sunrise advance
uses explicit$3F==6 predicate in ending-sunrise-timer.json after ordinary2400frames;
no natural full-clear claim. Guardian world-page-only edit failure does not reject
boss code or natural reachability: entity stream contract is the missing prerequisite.
Mode10-as-ending hypothesis rejected by viewer behavior and interactive consumer;
mode24 independently established by final-stage CD1F transition.

Strong actionable avenues remain for redirect: palette pointer/16-byte consumer
C3E0/C3F6; stage map/record bases$22–$29; bank8 entity streams; MMC1/callee bank
contracts and return continuations. They require consumer/extent or mapper contract
inspection beyond this easy-gain batch, not repeated long gameplay. No terminal
exhaustion claim. GenericData pattern batch22083bytes is complete structural work;
unknown semantics alone are not a reason to reopen it. Inspect exact primary
artifacts before changing accepted/rejected claims under evidence-policy.md.

No toolkit issues found; analysis/toolkit-issues.md. No blockers to next phase.

| Space/bank | Code | Data/image/text | Unknown |
|---|---:|---:|---:|
| PRG 00 | 2856 | 0 | 5336 |
| PRG 01 | 0 | 0 | 8192 |
| PRG 02 | 78 | 935 | 7179 |
| PRG 03 | 0 | 2144 | 6048 |
| PRG 04 | 71 | 1144 | 6977 |
| PRG 05 | 0 | 1072 | 7120 |
| PRG 06 | 71 | 905 | 7216 |
| PRG 07 | 0 | 1887 | 6305 |
| PRG 08 | 747 | 96 | 7349 |
| PRG 09 | 0 | 6276 | 1916 |
| PRG 10 | 1496 | 759 | 5937 |
| PRG 11 | 0 | 4764 | 3428 |
| PRG 12 | 0 | 398 | 7794 |
| PRG 13 | 0 | 1372 | 6820 |
| PRG 14 | 4796 | 172 | 3224 |
| PRG 15 | 1540 | 353 | 6299 |
| CHR 00 | 0 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 0 |

Header16bytes classified separately. Exact residuals:round-001/unknown-ranges.json.

## Round001 redirect completed — combined ready batch
Unique attempt redirect/r001-static-contracts; current handoff handoffs/round-001-redirect.md. Investigated connected boss20-state/projectile graph, palettes/descriptors/stage data, accepted-call and MMC1 return contracts, cinematic exports, sound and bank6 variant. Proposed61963 Unknown bytes (5850Code/56113Data),0 accepted. Primary patterns justify generic non-code without invented full stream/container schema. Exact ledger214bank-bounded slices covers97140Unknown bytes. Three stable leads updated with preserved histories. Runtime derived six-byte cursor patch resolves prior boss-page-only failure; representative guardian states1/2 observed artificially. No terminal exhaustion, classification edits or toolkit changes. See attempt proposal-review.md for actual deferrals and corrected overbroad grammar prerequisite; unchanged experiments need not replay.


## Round002 disassembly outcome

ROM classification: 86.58% (226983 / 262160 bytes classified; 35177 bytes unknown).

Accepted61963 previously Unknown bytes(5850Code/56113Data), after independent consumer/control-flow/bank/boundary/pattern review in [review](round-002/review.md). All three ready stable leads verified; histories retained in leads.json. Specific data rows before generic fallback; no natural-reachability assertion. Connected guardian/projectile, cinematic exports, sound handlers and bank6 continuations included, not merely initial lead spans. Independent ROM checks:111pattern slices,102animation records,55sound headers,6world tables; no conflicts. Fresh pass-002 validation/byte-identical verification successful. Exact per-bank counts, evidence coverage and complement are [summary](round-002/summary.json); 118 residual intervals/35177Unknown bytes. Residual selector/indirect/bank-return contracts require new targeted research after current-source commentary; no terminal exhaustion. No unchanged gameplay replay/new coverage. No toolkit issues found; [report](toolkit-issues.md). Historical commentary and all checkpoints preserved.


## Round003 disassembly outcome

# Round003 disassembly complete — ROM incomplete

ROM classification: 96.28% (252406 / 262160 bytes classified; 9754 bytes unknown).

Input pass-002; fresh output [pass-003](../maps/pass-003.json), [verification](pass-003-verification.json). State/current/checkpoint byte-identical SHA256 `32c85aa4114b39b07fd8a49a4e9144782707359b8a4acd2dfbb5801a01d18a8d`; configured binary map validation and generated assembly rebuild passed byte-identically. ROM and previous checkpoint unchanged. Exactly one substantive pass accepted25423 current Unknown bytes:9516Static Code+15907Static Data. Current27021Code/94297Data/131072Image/16Text. All1270regions have evidence/comments,406labels. [Independent reasoning](round-003/review.md), [242primary ROM checks](round-003/independent-review.json), [accepted regions](round-003/accepted-regions.json), [summary](round-003/summary.json), [exact93interval/9754byte complement](round-003/unknown-ranges.json).

Three ready IDs R002-PRODUCED-ACTORS,R002-STREAMS-ANIMATION,R002-INDIRECT-MAPPER verified; histories preserved. All limited structural proposals accepted with no rejected subspan. Producer/state/stack/bank contracts assessed independently of decoding. Specific bounded structures precede generic screen/animation/attribute fallback; unusual original bytes preserved. New annotations Static; no new fetch/natural reachability claim. Map8184Observed/244222Static is provenance, not execution coverage. Historical round0014302opcode-start/8707byte metric remains historical; no new union coverage computed.

Physical8KiB PRG counts; header16 and CHR131072 fully classified:

| Bank | Code | Data/text | Unknown |
| --- | ---: | ---: | ---: |
| 0 | 3108 | 5069 | 15 |
| 1 | 0 | 8192 | 0 |
| 2 | 2722 | 3151 | 2319 |
| 3 | 0 | 8186 | 6 |
| 4 | 1843 | 3304 | 3045 |
| 5 | 0 | 8186 | 6 |
| 6 | 3292 | 3174 | 1726 |
| 7 | 0 | 8186 | 6 |
| 8 | 761 | 7428 | 3 |
| 9 | 0 | 8192 | 0 |
| 10 | 4161 | 4009 | 22 |
| 11 | 0 | 8192 | 0 |
| 12 | 761 | 7428 | 3 |
| 13 | 0 | 8192 | 0 |
| 14 | 6158 | 1080 | 954 |
| 15 | 4215 | 2328 | 1649 |

Existing broad stages1–6/dragon/STAFF/guardian artificial0→1→2 evidence reused without unchanged replay; no natural boss defeat/full-clear/fidelity claim. No concrete gameplay experiment would distinguish these static contracts. Remaining uncertain actor entry/state domains, mapper-changing/inline/indirect stops, short headers/trailers and ungrounded fixed fragments are explicit in the exact ledger and linked prior dispositions. Pool limit<=16 is conditional on count accuracy, not a complete all-writer invariant. These are redirect questions after commentary, not terminal exhaustion. All supported connected continuations were included; no ready byte slice deliberately reserved.

Next separate phase: full current-source commentary carry-forward. Existing1158entry/1013unit commentary remains untouched at sourceSHA52e1dbe8ae361c53afedb83dde2291c79322a07e25a8ede0263be19a86653deb; its readability gate covers pass-002 only. Final editorial audit pending. [Invariants](round-003/final-invariants.json). No toolkit issues found; [persistent report](toolkit-issues.md). No toolkit edits, archive, cleanup, publication or downloads; internal ROM/state/source/assets remain local.



# Round004 disassembly complete — ROM incomplete

ROM classification: 99.98% (262118 / 262160 bytes classified; 42 bytes unknown).

Input pass-003; fresh output [pass-004](../maps/pass-004.json), [verification](pass-004-verification.json). State/current/checkpoint SHA256 `173cd934e756c15283e09fb09a6ddc11f96db1d2b3b8d9a3ed4054a25ee964fc`. Configured binary validation and generated assembly rebuild passed byte-identically. Exactly one disassembly pass accepted9712 previously Unknown bytes:8186Static Code+1526Static Data. Current35207Code/95823Data/131072Image/16Text. All1459regions have evidence/comments,482labels. [Independent role/competing-interpretation review](round-004/review.md), [302primary ROM checks](round-004/independent-review.json), [accepted regions](round-004/accepted-regions.json), [summary](round-004/summary.json), [exact14interval/42byte complement](round-004/unknown-ranges.json).

Ready IDs R003-STREAM-ACTOR-CONTRACTS,R003-STATIC-SUFFIX-VARIANTS,R003-RESIDUAL-DATA verified; histories preserved in leads.json. All supported proposal intersections and connected continuations accepted; no rejected byte span. Two localized wording corrections: physical00400A tail is FFFF,C000,C000 rather than three C000 words; bank1$9417 emits type09 at9433, not type0A. Generic tail Data and semantic helper Code remain justified independently. Producer/state/helper/control/stack/mapper and RAM consumer contracts reviewed beyond decoder consistency. No new observation/natural-reachability claim. Provenance253934Static/8184Observed is not execution coverage; no new union execution metric computed.

Physical8KiB PRG counts; header16 and CHR131072 fully classified:

| Bank | Code | Data/text | Unknown |
| --- | ---: | ---: | ---: |
| 0 | 3108 | 5081 | 3 |
| 1 | 0 | 8192 | 0 |
| 2 | 4940 | 3249 | 3 |
| 3 | 0 | 8192 | 0 |
| 4 | 4647 | 3538 | 7 |
| 5 | 0 | 8192 | 0 |
| 6 | 4831 | 3358 | 3 |
| 7 | 0 | 8192 | 0 |
| 8 | 761 | 7428 | 3 |
| 9 | 0 | 8192 | 0 |
| 10 | 4176 | 4013 | 3 |
| 11 | 0 | 8192 | 0 |
| 12 | 761 | 7428 | 3 |
| 13 | 0 | 8192 | 0 |
| 14 | 6941 | 1250 | 1 |
| 15 | 5042 | 3134 | 16 |

Residual42bytes: seven3-byte EE0080 prefixes (banks0,2,4,6,8,10,12), four bytes physical008566, isolated RTS at01C17A/01EB62/01EBE0/01EC51, JMP DCFF at01EFCF, ten-byte trailer020000. Exact identities and inherited localized ambiguity reasons remain in the residual ledger and r003 unknown-dispositions.json; unreferenced isolated opcodes/pointer pairs alone do not establish structural role. No terminal exhaustion claim. Existing broad progression stages1–6/forced flight/STAFF/guardian0→1→2 saved evidence reused; no unchanged gameplay replay, arbitrary sweep, full-clear or fidelity claim.

Next separate phase: full current-source commentary carry-forward, then redirect on residual structure. Prior complete1363entry/1375unit commentary remains unchanged with sourceSHA7a8cb4f373fed52cfc0ec4e562ede690ded2569aa2dfa64851fe8cfd7ab3a7aa and readingSHAfdbdb9cd74aa3d1cb08d40663ed84956622b9524ee142a736e588886ccff4835; that readability gate covers pass-003 only. Final editorial audit pending. [Final invariants](round-004/final-invariants.json). No toolkit issues found; [report](toolkit-issues.md). All historical checkpoints/evidence preserved. No toolkit/source/ROM edits, cleanup/archive/publishing/downloads; internal ROM/state/source/assets stay local.


# Round005 disassembly complete — ROM incomplete

ROM classification: 100.00% (262153 / 262160 bytes classified; 7 bytes unknown).

Input pass-004; fresh output [pass-005](../maps/pass-005.json), [verification](pass-005-verification.json). State/current/checkpoint SHA256 `008a04f340041b2d6ccef2745cb3c1fd0b82b3364e82bf39cbac3fa5944f2ec4`. Configured binary validation and generated assembly rebuild passed byte-identically. Exactly one pass accepted35 priorUnknown bytes:21StaticCode+14StaticData. Current35228Code/95837Data/131072Image/16Text. All1468regions carry evidence/comments; 483labels. [Independent reasoning](round-005/review.md), [primary checks](round-005/independent-review.json), [accepted annotations](round-005/accepted-regions.json), [summary](round-005/summary.json), [exact residual](round-005/unknown-ranges.json).

R004-RESET-VENEERS verified conditional mode2C000/reset-vector/operand/highbit-to-mode3/C003 continuation contract; pre/post physical banks explicit. Actualmode2 production/naturaluse unresolved. R004-VALIDATED-FOOTER verified three local checksum domains plus matching format fields; no unavailable external-page read claim. R004-RESIDUAL-PAIR verified genericData only after boundaries/overlapping-code alternative and coherent words considered; rejected actualtype14-directory premise preserved. Histories retained. All new annotations Static; provenance 253969Static/8184Observed is separate from execution coverage. No new execution union metric.

Physical8KiB PRG counts; header16 and CHR131072 fully classified:

| Bank | Code | Data/text | Unknown |
| --- | ---: | ---: | ---: |
| 0 | 3111 | 5081 | 0 |
| 1 | 0 | 8192 | 0 |
| 2 | 4943 | 3249 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 4650 | 3542 | 0 |
| 5 | 0 | 8192 | 0 |
| 6 | 4834 | 3358 | 0 |
| 7 | 0 | 8192 | 0 |
| 8 | 764 | 7428 | 0 |
| 9 | 0 | 8192 | 0 |
| 10 | 4179 | 4013 | 0 |
| 11 | 0 | 8192 | 0 |
| 12 | 764 | 7428 | 0 |
| 13 | 0 | 8192 | 0 |
| 14 | 6941 | 1250 | 1 |
| 15 | 5042 | 3144 | 6 |

Seven residual bytes in five intervals: 01C17A/01EB62/01EBE0/01EC51 singleton60; 01EFCF..01EFD2 4CFFDC. Exact bounds known, code-versus-data ambiguous; single instruction semantics/neighbor placement and analogous forwarding arm insufficient for stub classification. Localized reasons in review.md and prior redirect findings. No speculative seven-byte classification, no terminal exhaustion or completion from rounded100.00%.

Existing stages1–6/flight/STAFF/guardian0→1→2 evidence reused; no changed useful runtime contract, unchanged replay or arbitraryPC injection. No natural full-clear or fidelity assertion. Supported connected continuations already classified. Next separate full current-source commentary carry-forward, then redirect; final editorial audit pending. Prior1473records/1706units commentary unchanged at sourceSHA51b69156491b10d2d043333d178d461a3222fc9acf68f5653ed465f9fd33f8a1 and readingSHA19dda96bfc5c8dae8350ead30a70303766e28f42f08aac68aa2d02d11fb67160; gate covers pass-004. [Invariants](round-005/final-invariants.json). No toolkit issues found; [persistent report](toolkit-issues.md). No toolkit edits, archive/cleanup/publishing/downloads; inputROM/history preserved and all internal source/assets/state local.


# Round006 disassembly complete — ROM incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Exactly one pass accepted6StaticCode bytes from R005-ACTION-EPILOGUES (01EB62/01EBE0/01EC51) and R005-ITEM-REMOVAL-ARM (01EFCF..01EFD2). Both leads verified. Independent combined assessment and strongest separator/constants alternatives: analysis/round-006/review.md; immutable byte/boundary checks: independent-review.json; exact annotations: accepted-regions.json in that directory. Action epilogues rely on three selected procedural endpoints and matching helper/stack contracts; item arm on complete14byte parallel control skeleton, independently entered counterpart and encoded endpoint. Not opcode semantics alone. No observed fetch, actual entry, original compiler or natural-use claim.

Fresh pass-006 validated and rebuilt byte-identically: maps/pass-006.json, generated/pass-006, analysis/pass-006-verification.json. State/current/checkpoint SHA256 `4cfd9c4bdeb2d1044feacc4dc17991397468dde7152031f0ec34a117887158a9`. Current kinds {'Data': 95837, 'Image': 131072, 'Text': 16, 'Code': 35234}; provenance {'Static': 253975, 'Observed': 8184}. All1472 regions have evidence/comments; 483labels. Classification provenance is separate from execution coverage; no new execution metric. Exact counts and residual ledger: analysis/round-006/summary.json and unknown-ranges.json.

Physical8KiB PRG counts; header16 and CHR131072 fully classified:

| Bank | Code | Data/text | Unknown |
| --- | ---: | ---: | ---: |
| 0 | 3111 | 5081 | 0 |
| 1 | 0 | 8192 | 0 |
| 2 | 4943 | 3249 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 4650 | 3542 | 0 |
| 5 | 0 | 8192 | 0 |
| 6 | 4834 | 3358 | 0 |
| 7 | 0 | 8192 | 0 |
| 8 | 764 | 7428 | 0 |
| 9 | 0 | 8192 | 0 |
| 10 | 4179 | 4013 | 0 |
| 11 | 0 | 8192 | 0 |
| 12 | 764 | 7428 | 0 |
| 13 | 0 | 8192 | 0 |
| 14 | 6941 | 1250 | 1 |
| 15 | 5048 | 3144 | 0 |

Sole residual physical01C17A/CPU C16A, bank14 effective[null,null,14,15], byte60. Exact bound before independently entered C16B secure; local predecessor restores interrupt registers and RTIs, differing from accepted action RTS stack contract. Retained code versus separator remains unresolved. No speculative singleton classification or completion from rounded100.00%. No terminal exhaustion claim.

Broad stages1–6/flight/STAFF/guardian0→1→2 evidence reused; no changed useful discriminator warrants replay or arbitraryPC injection. Prior commentary1473records/1819units and sourceSHA7cb7cfe5bc7e3dcb063ecbfe86baed5724ba87ad66f7cafa37338dc735261359 remain untouched for separate carry-forward. Next separate full current-source commentary, then redirect on sole residual and revised constraints; final editorial audit pending. No toolkit issues found; persistent report analysis/toolkit-issues.md preserved. No toolkit edits, archive, cleanup, publishing or downloads; inputROM/source/assets/state and history remain local. Invariants: analysis/round-006/final-invariants.json.

## Round007 manual residual disposition

Explicit user authorization changed the handling contract: exact current residual<=10bytes may receive batch-only generic Data/Manual fallback. Verified singleton physical01C17A length1 and applied it, covering262160/262160bytes with0Unknown. This is not affirmative noncode evidence; prior retained RTS versus separator ambiguity remains. No new runtime evidence or unchanged experiment. Exact record, per-bank counts, state/export validation, fresh byte-identical checkpoint and follow-up scope: [disassembly handoff](handoffs/round-007-disassembly-manual-fallback.md). Prior rejection/lead histories remain valid historical findings. No toolkit issues found.
