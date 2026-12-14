# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 001 disassembly in progress
Baseline established and verified byte-identical: maps/baseline.json,
generated/baseline, analysis/baseline-verification.json. Configured binary in use.
Live session has startup trace (capacity 2000); 300-frame/10M-operation/10s request
hit execution timeout and retained state. Captured analysis/round-001/start.ppm
and PNG inspection derivative. Vector-root static/observed discovery running.
No classification count or completion claim yet; no baseline imported as evidence.

### Static batch saved
Internal state and current map now saved/validated. Vector closure, reviewed exact
nonoverlapping boundaries: 9,214 static instructions / 19,434 bytes in 27 blocks;
header 16, vectors 6 and CHR pattern image 32,768 also classified. Discovery only
unresolved control diagnostic: physical 20130 indirect dispatch. All static code
kept Static rather than Observed. Fixed effective PRG [0,1,2,3].
Intermediate ROM classification: 79.67% (52,224 / 65,552 bytes classified;
13,328 bytes unknown). Fresh final checkpoint still pending, more data inspection
and broad progression pending. Title is Ghostbusters, localized English licensing;
exact revision not independently established.
Gameplay: reset, traced request frame target 300/10M ticks/10s timed out at frame26;
trace disabled, +180 frames -> title frame206. Start 2 frames, release180 ->388;
Start30, release120 ->538; Start300, release ->838 credits. All these are natural.
Named snapshot export at frame538 persisted analysis/round-001/title.snapshot.
Next: press/release Start after credits, inspect map complement, identify state
transition contract for shortcuts. No toolkit issues found so far; timeout bounded
and state retained as documented.

Correction to input recipes: all earlier `{button,pressed}` calls were accepted
but silently ignored by NES input (NES-001 in toolkit-issues.md). Therefore frames
0..1648 were no-input natural attract/title/legal sequence, not actual Start.
NES uses `{buttons:["start"],port:1}` and release `{buttons:[],port:1}`. Replaying
should use corrected array API. 600-frame request from958 timed out at1528;
subsequent120 reached1648. Correct Start experiment now running.
Checkpoint pass-001-static verified byte-identical, map hash
10261701062ebefec273e6051b3ea1d5a317e2c442b8ebb29b7f2cb44268a32d.

### Connected data and audio batch
Saved/validated current map after 17 data intervals and 44 bytes of static music
command handlers. 65,419 classified / 65,552 total; 133 unknown bytes in nine small
code-like gaps. Reference inventory: analysis/round-001/references.json; initial
unknown complement: analysis/round-001/unknown-initial.json. Specific PCM voice
$BDB2-$C6FF established by nibble DAC consumer $B30C and exact $C7 endpoint.
Five audio-command vector/handler contracts classified separately from unresolved
natural selector use. Broader sprite/text/music data kept generic where exact
subformats were unproved; indexed consumers/pattern inspection recorded in map.
Gameplay city movement confirmed. Position shortcuts from clean frame2033 snapshot:
RAM $006E,$006F=[82,14], A+Right120 hit YOU NEED A BEAM (failed destination);
restore then [94,14], no buttons2 then A+Up120 entered road scene, 113m remaining.
This is artificial progression, not yet shop interior (capture filenames provisional).
Continuing drive and city-to-Zuul progression; all PRG context [0,1,2,3].

### Static helper contract batch
Reviewed decimal-pointer/scratch ABI and exact stack/shared tails: classified
91-byte $E0A8-$E102 helper group, 11-byte six-digit increment wrapper $DE05,
6-byte audio-disable helper $CCAF, and 8-byte NMI-command preamble $DE37.
These are static calling contracts; original callers/natural reachability unproved.
Current internal classified total 65,535; 17 bytes remain ambiguous in five gaps
(physical $2500..2501,$2978..297B,$2B60..2B6B,$7313..7314,$735E..735F).
Broad gameplay: corrected shop route [94,14] A+Up initiated driving. A30 then
Up+Left180 (113m ->3m), Up+Right120 reached shop interior frame2485.
Shop A20, release2, Down10 exercised purchase/navigation. These are artificial
scenario descendants of city position edit; no claim of normal reachability.

### Later progression achieved
Clean city2033 restore; buttons=[]; patch $6E..6F=[70,62], PK $56..59=[0,0,0,9],
money $5A..60=[0,0,0,0,2,0,0], equipment $36..37=[255,255]; wait2 frames,
A+Up180 then Up180 then release300 ->stairs at2695 (screenshot zuul-after-drive,
stairs.snapshot). $84=11 confirmed Zuul destination. Representative A+Right10,
release2,A10 performed under trace; patch $D6=23 uses inspected floor>=23
transition at $A626 to initialized rooftop entry $EAE8, now running180 frames.
Broad progression is artificial from explicit patches; not natural ending proof.

Fresh checkpoint pass-001 succeeded: maps/pass-001.json, generated/pass-001,
analysis/pass-001-verification.json. Map SHA256
f1390969cf90cdcfa0b0bf18877aff59080d8de03eea7aed5d6c3dde221f502e.
Byte-identical true. Further gameplay below does not change structural map.
Stairs floor edit succeeded: rooftop boss rendered at frame2897, saved
rooftop.snapshot and rooftop.png. A+Right10 under trace then A90 representative
movement/fire. Inspect $0669/$066A for success/failure; source $ED7C/$ED87
selects ending via $0669, so practical ending shortcut prepared at pre-ending save.

Rooftop trace sample timeout correction: requested10 frames/1M ticks/5s reached
8 frames (2897->2905), then tracing disabled and A90 ->2995. Actual accepted
instruction coverage saved in analysis/round-001/rooftop-execution.json:
1,039 unique physical opcode starts plus contexts; artificial=true. Frame sample
is not natural coverage. $0669..66A were[0,0]. Patched $0669=1 at2995 to exercise
inspected win branch $ED87 (clean pre-ending.snapshot), +180 ->3175 victory beam
animation; +300 continuation running. Structural map unchanged after pass-001.

Win flag shortcut reached full ending text atframe3475; saved ending.png and
ending.snapshot; +300 ->3775 continued ending. Natural victory remains unproved.
Capture-scene alternative: restored city2033, patches equipment$36..38=[255,255,3],
active building2 timer$8B=32, position[58,14],wait2,A+Up180,Up+Left300. Failed:
remained city because x58 is street intersection, not building center ($80..84=0).
Corrected geometry x70 between street58/82 supplies building2 north; distinct
source-guided test [70,14] now running with same equipment/timer, A+Up180 then
Up+Right300. This is bounded representative encounter exploration, no ROM edits.

## Round001 disassembly final — incomplete

Final contract review accepted $AB50-$AB5A (physical11104..11114) as a bounded
four-store cartridge-write routine. Exact X counter, branch-to-STA loop, RTS ABI,
known fixed mapping and adjacent endpoints support static code independently of
intended effect or actual caller. Prior17-byte residual narrowed to6; history and
correction recorded in investigation.md and D006. Three isolated RTS bytes and
JMP-to-return trampoline still require role discrimination; not rejected merely
for unknown natural callers. All code classifications remain Static.

ROM classification: 99.99% (65546 / 65552 bytes classified; 6 bytes unknown).

Code19605; Data13173; Image32768. Per physical8KiB PRG bank:

| Bank | Code | Data | Classified | Unknown |
| --- | ---: | ---: | ---: | ---: |
| PRG0 | 8187 | 5 | 8192 | 0 |
| PRG1 | 4928 | 3260 | 8188 | 4 |
| PRG2 | 1660 | 6532 | 8192 | 0 |
| PRG3 | 4830 | 3360 | 8190 | 2 |

Header16 data; CHR0..3 each8192 image/8192 classified/0 unknown.
Full per-bank physical intervals in round-001/classification-final-counts.json.
53 regions, all evidence annotated. Generic data roles have bounded consumer/
pattern inspection; individual schemas and full source commentary remain separate.

Gameplay achieved title/legal, natural city/movement, artificial road/shop purchase,
active-building capture, Zuul stairs, rooftop Gozer and victory ending. Failed
position attempts and corrected recipes preserved in scenarios.json and gameplay.md.
Final capture at2515, A+Left60,B+Right60, then A2 traced ->2637. Actual samples
rooftop1039 and capture665 opcode starts (union1514), aggregate_dropped0;
capacity0 detail drops are deliberate. Earlier startup800 and city1006 samples were
session-local and are not summed as complete coverage. No natural win claim.

End-of-pass map.validate/save/export succeeded. Latest verified checkpoint:
maps/pass-001-reviewed.json / generated/pass-001-reviewed /
analysis/pass-001-reviewed-verification.json. byte_identical=true, map hash
 d54a7104f9c4d0f788b0b69215bc703ec0b32a8e573524a856b67d0c3147bae8.
Previous checkpoints baseline,pass-001-static,pass-001,pass-001-final preserved.
Input hash checked by run.py; original input/game.nes unchanged.

Toolkit:one confirmed bug NES-001 (NES input silently ignores shared documented
button/pressed fields); no suspected bugs, missing features or blockers. Full
report: [toolkit-issues.md](toolkit-issues.md). Workaround full buttons arrays used.
No toolkit modifications. Disk22GiB free; scratch8KiB; cited evidence retained.
Next: full current-source commentary, then redirect D006 exact residual audit.
No further broad gameplay loop is needed for this structural question.

## Round001 commentary active
Prepared supported commentary workspace from pass-001-reviewed (map SHA256
 d54a7104f9c4d0f788b0b69215bc703ec0b32a8e573524a856b67d0c3147bae8).
Frozen before/, baseline.json and phase1-state.json retained. Preparation rebuild
byte-identical. Full source readability review pending; exact source inventory is
commentary/review.json (57 physical entries including four unknown spans).
Current phase remains commentary until all classified source is reviewed.

## Round001 commentary complete — current-source scope

Completed all current-source readability, not a partial repair: 57/57 physical
entries and 397 semantic/control/data units reviewed; no remaining readability
range. Named 1,206 source entry/branch/data labels, shared hardware/RAM variables,
mode aliases, OAM fields and video constants. All numeric branch/call destinations
now resolve to local source symbols. Comments explain meaningful systems and
preserve uncertainty, physical storage and fixed effective PRG context [0,1,2,3].

Reviewed header, 19,605 code bytes, 13,173 data bytes, 32,768 image bytes and six
unknown bytes. Classification unchanged at 65,546/65,552. Unknown intervals:
[9472,9473), [10616,10619), [29459,29460), [29534,29535).
No new execution/reachability evidence or structural classification was asserted.

Supported commentary verify freshly passed byte_identical=true; reading-after.asm
refreshed. Final game.asm hash
692d87fd1740bc415bf99ea5b49475a33066d12e6f92fea139e31d7cdf71e9cc.
Original input hash unchanged. Current map, checkpoint, state and frozen commentary
baseline all retain d54a7104f9c4d0f788b0b69215bc703ec0b32a8e573524a856b67d0c3147bae8.
[Coverage and hashes](round-001/commentary-coverage.json),
[handoff](handoff-round-001-commentary.md),
[source review](../commentary/review.json),
[verification](../commentary/verification.json),
[reading copy](../commentary/reading-after.asm).

Remaining: structural D007 review in redirect; some game meanings and mixed data
schemas remain tentative, with mechanics explained locally. Final editorial audit
remains pending for terminal acceptance. No readability backlog remains.
Toolkit summary: inherited one confirmed bug NES-001, zero suspected bugs/missing
features, no blockers or new findings; [report](toolkit-issues.md). No toolkit edits,
archive, publication or deletion performed.

## Round001 redirect complete — incomplete classification

Input/output checkpoint pass-001-reviewed remains unchanged, map SHA256
 d54a7104f9c4d0f788b0b69215bc703ec0b32a8e573524a856b67d0c3147bae8.
D007 focused role audit examined all four residuals independently: local
branch/return contracts, encoded pointers, audio indirect dispatch domain,
stack operations and nearby indexed reads. Independent source uncertainty and
generic-region triage supplied no further actionable structural avenue.
[Primary residual evidence](redirect/round-001-role-audit/residual-evidence.json)
and [compact rejection review](redirect/round-001-role-audit/review.md) retain exact
claims, counterexample scopes and combined constraints. No replay or mutations.
D007 is blocked on discriminating structural evidence; zero ready leads and zero
proposed bytes. This is a completed focused investigation, not interrupted work.
65,546/65,552 classified; exact six-byte complement unchanged at
[9472,9473), [10616,10619), [29459,29460), [29534,29535).
Coordinator must inspect rejection reasoning before terminal incomplete acceptance;
final editorial audit remains pending. No full hardware/natural-win claim.

## Final editorial acceptance passed; classification incomplete

Completed targeted final editorial acceptance using 57 reviewed regions and 397
units. Fixed 143 branch names that confused immediate constants with RAM roles;
corrected the $FEF2 motion helper to ComplementMotionByte ($FF-A), clarified audio
selector certainty, corrected review paths and refreshed source locations.
Current uncertainty notes now reference completed D007 review with no ready lead.
No structural changes or new gameplay/execution claims.

[Editorial assessment](../commentary/editorial-audit.md),
[audit](../commentary/audit.json) and
[verification](../commentary/verification.json): supported final audit passed
ok=true, byte_identical=true, editorial_audit=true, 57 regions/397 units.
Reading-after.asm refreshed. Final source hash
17e90f37dad72b8bc93b5757d5dc1d86747db40d496c16fc7ea69ab76788cf55;
[full final hashes/checks](final-editorial-checks.json).
Map/state/frozen-baseline hash remains
 d54a7104f9c4d0f788b0b69215bc703ec0b32a8e573524a856b67d0c3147bae8.
ROM hash unchanged. Classification remains 65,546/65,552 with six unknown bytes.
No readability/editorial gaps remain; no claim of whole-ROM completion.
[Final editorial handoff](handoff-final-editorial.md) is ready for coordinator
inventory/options. No archive, cleanup, publication or toolkit edits performed.
Toolkit: inherited confirmed NES-001 remains nonblocking; no new findings.

## Coordinator terminal handoff — orchestration finished

Round001 phases ran sequentially in separate workers: disassembly, full current-source
commentary, redirect; followed by targeted final editorial acceptance in the
commentary worker. Input baseline initialized; final output pass-001-reviewed.
D001–D006 verified/partially resolved history retained; D007 investigated and blocked
on discriminating role evidence, zero ready leads or proposed bytes. No interrupted
phase or running worker remains. Coordinator inspected compact rejection reasoning
and decisive primary source/evidence; no useful revised inference/test survives.

ROM classification: 99.99% (65,546 / 65,552 bytes classified; 6 bytes unknown).
Residual half-open physical intervals: [9472,9473), [10616,10619),
[29459,29460), [29534,29535). Classification remains incomplete. Workflow termination
is not whole-ROM completion. Reopening conditions and durable frontier are retained.

Current-source editorial acceptance complete:57/57 regions,397/397 units, no known
readability gaps. Supported final audit freshly rebuilt byte-identically and
refreshed reading-after.asm. Coordinator confirmed current source hashes, exact
reading expansion, unchanged ROM and structural checkpoint, map/store validation,
no ready leads and complete archive document accounting.
[Terminal verification](terminal-verification.json),
[terminal handoff](terminal-handoff.md),
[final editorial handoff](handoff-final-editorial.md).

archive-options.json explicitly selects seven additional final Markdown documents;
omitted_documents=[] because no disposable scratch Markdown exists. All unrecognized
Markdown in analysis/commentary accounted for under inspected archive.py contract.
No archive execution, cleanup, workspace deletion, publication or toolkit edits.
All source/assets/internal evidence remain local; only supported ROM-free portable
mapping is a sharing deliverable. One confirmed toolkit input API bug NES-001 has
a documented workaround and is nonblocking.


## USER fallback batch — separate disassembly phase complete

Input checkpoint pass-001-reviewed; output fallback-20261213. Explicit USER batch
exception authorizes generic Data / Manual / unknown meaning for at most ten
current residual bytes only. Exact complement verified FIRST as [9472,9473),
[10616,10619), [29459,29460), [29534,29535), total 6. Prior ambiguity remains;
this is USER fallback, not proven/observed data. Supported map.annotate added ids
54..57, confidence 0, explicit uncertainty; all prior regions and source preserved.
No redirect research or new execution evidence. No leads consumed/produced;
D007 historical evidence remains blocked, not retroactively verified.

ROM classification: 100.00% (65,552 / 65,552 bytes classified; 0 bytes unknown),
under the USER exception. Evidence-backed: 65,546 (99.99084696119111%); Manual
fallback: 6. Strict evidence-only classification remains 99.99%; map annotation
coverage is 100%, not proof of every byte's structural role. Per-bank counts,
authorization, prior ambiguity and source/checkpoint hashes are retained in
[fallback conclusions](fallback-20261213/conclusions.md) and
[verification](fallback-20261213/verification.json).

Map validated; state/export identical. Fresh checkpoint generation/rebuild passed
ok=true, byte_identical=true: [checkpoint verification](fallback-20261213-verification.json).
Configured release binary used. Unchanged ROM and existing commentary source;
next phase is separate commentary rebase plus final audit, preserving prior review
credit. No toolkit edits/archive/deletion/publication. Toolkit: inherited confirmed
NES-001 nonblocking; no new findings, suspected bugs or missing features.

## Fallback commentary and final editorial phase complete

Fresh supported baseline prepared after preserving the entire previous commentary
under analysis/round-002/commentary. All 57 physical review entries and 397 units
carried by physical identity; four Manual fallback spans and changed uncertainty
claims received targeted editorial review. All currently classified source meets
the readability standard; no pending source range or known editorial gap remains.
The six fallback bytes remain unknown in meaning, not proven/observed data.

Final strict supported commentary audit passed ok=true, byte_identical=true,
reviewed_regions=57, reviewed_units=397, editorial_audit=true, with fresh rebuild
and refreshed reading-after.asm. Map/state checkpoint remains fallback-20261213;
65,546 evidence-backed bytes plus six Manual fallback bytes, zero Unknown map bytes.
[Commentary/final handoff](handoff-fallback-commentary.md) records scope and hashes.
No redirect research, toolkit edit, archive, deletion or publication. Coordinator
owns archive-options and final coordinator conclusions.

## Coordinator final batch acceptance

ROM classification: 100.00% (65,552 / 65,552 bytes classified; 0 bytes unknown),
including explicit USER exception: 65,546 proven plus six Manual fallback bytes.
Coordinator independently verified exact additions and preserved prior regions;
map/store validate and strict commentary audit freshly passes byte_identical=true,
editorial_audit=true, 57 regions/397 units. Current reading copy refreshed.
Final fallback record, prior ambiguity and authorization retained in
[fallback conclusions](fallback-20261213/conclusions.md) and
[terminal handoff](fallback-terminal-handoff.md). Archive selection refreshed to
account for preserved prior commentary and every Markdown document. No archive,
deletion, publication, toolkit change or new structural/reachability proof.
