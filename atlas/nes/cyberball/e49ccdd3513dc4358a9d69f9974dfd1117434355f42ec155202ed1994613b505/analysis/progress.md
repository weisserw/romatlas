# Disassembly progress

## Coordinator log (goal.md orchestration)

Disk note: ~1.9 GB free on / at round-1 start (94% used). Workers must keep
traces/captures bounded and reuse one scratch dir (analysis/scratch/ or /tmp scratch, cleaned).

| Round | Phase | Status | Input checkpoint | Output checkpoint | Handoff | Leads consumed/produced | Verification |
|---|---|---|---|---|---|---|---|
| 1 | disassembly | done (pass incomplete-ROM; 100.00% classified, static/generic claims unreviewed) | baseline | pass-001 | analysis/handoffs/round-1-disassembly.md | consumed none; produced L1-L4 | pass-001 byte_identical ok |
| 1 | commentary | done (gate met; coordinator spot-checked bank-11 robot interpreter) | pass-001 | commentary/source/game.asm (reading-after.asm) | analysis/handoffs/round-1-commentary.md | L1 resolved statically (clock $0669/$0670); L2 reinterpreted (sfx sequencer) | commentary verify byte_identical ok |
| 1 | redirect | done (attempt analysis/redirect/r1-a; another cycle justified) | pass-001 + round-1 commentary | (no map change) | analysis/handoffs/round-1-redirect.md | consumed L1-L4 (L1 confirmed, L2 superseded, L3/L4 partial); produced ready R1-1..R1-10 | n/a |
| 2 | disassembly | done (100.00%; Code 34252 [Obs 25288/Static 8964]) | pass-001 | pass-002 | analysis/handoffs/round-2-disassembly.md | R1-1..R1-8,R1-10 verified/applied; R1-9 to commentary | pass-002 byte_identical ok |
| 2 | commentary | done (gate met; round-1 commentary preserved in analysis/round-1/) | pass-002 | commentary/source/game.asm | analysis/handoffs/round-2-commentary.md | R1-9 applied | commentary verify byte_identical ok |
| 2 | redirect | done (attempt analysis/redirect/r2-a; one more cycle justified) | pass-002 + round-2 commentary | (no map change) | analysis/handoffs/round-2-redirect.md | produced ready R2-1..R2-5 | n/a |
| 3 | disassembly | done (100.00%; Code Obs 25413/Static 8839; 47 NtPage splits) | pass-002 | pass-003 | analysis/handoffs/round-3-disassembly.md | R2-1, R2-4, R2-5 done; R2-2/R2-3 to commentary | pass-003 byte_identical ok |
| 3 | commentary | done (gate met; round-2 commentary preserved in analysis/round-2/) | pass-003 | commentary/source/game.asm | analysis/handoffs/round-3-commentary.md | R2-2, R2-3 applied | commentary verify byte_identical ok |
| 3 | redirect | done (attempt r3-a; terminal recommendation; rejection review in analysis/redirect/r3-a/notes.md, coordinator-reviewed: sound, no corrected inference found) | pass-003 + round-3 commentary | (no map change) | analysis/handoffs/round-3-redirect.md | produced R3-1, R3-2 (commentary), R3-3 (map labels/notes) | n/a |
| 4 (final acceptance) | disassembly (labels/notes only) | done (100.00%; no type/boundary change) | pass-003 | pass-004 | analysis/handoffs/round-4-disassembly.md | R3-3 verified/applied | pass-004 byte_identical ok |
| 4 (final acceptance) | commentary + final editorial audit | done (audit ok; round-3 commentary preserved in analysis/round-3/) | pass-004 | commentary/source/game.asm, reading-after.asm | analysis/handoffs/round-4-commentary.md | R3-1, R3-2 applied | commentary audit ok, byte_identical, editorial_audit true |

Coordinator rejection-review assessment (round 3): decisive artifacts r2-a static-islands.txt /
control-edge-conflicts.txt and r3-a logs support that residual questions are reachability/semantic only;
no counterexample scope overreach found. Every byte classified -> proceed to final acceptance:
R3-3 map label/note refresh (pass-004), then commentary carry-forward + R3-1/R3-2 + final editorial audit.

Printed to user after round 4 disassembly: ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
Current phase: TERMINAL HANDOFF (orchestration workflow complete, 2026-11-30).

## Coordinator terminal handoff

- Final: ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- Final checkpoint: pass-004 (maps/current.json == maps/pass-004.json; analysis/pass-004-verification.json ok, byte_identical).
- Commentary: commentary/source/game.asm (reading copy commentary/reading-after.asm); commentary/audit.json ok, byte_identical,
  editorial_audit true; review.json editorial_audit reviewed (1314 regions / 1475 units).
- Terminal basis: round-3 redirect rejection review (analysis/redirect/r3-a/notes.md) assessed sound by coordinator;
  R3-1..R3-3 applied in round 4; no further ready leads or justified new methods.
- Honest residuals (not classification gaps): 8839 B code classified from static structure only (incl. 22 unreferenced
  islands, 743 B, reachability unresolved — not claimed dead); code observed only under RAM patches is not natural
  reachability; several data tables lack a known reader (generic data); tentative meanings listed in commentary/uncertainties.md.
  No full hardware/game compatibility claim. Toolkit issues TK-001..TK-003 in analysis/toolkit-issues.md.
- Archive preparation: archive-options.json written (handoffs + redirect notes selected; superseded round-N commentary
  snapshots/boilerplate omitted; all analysis/ and commentary/ Markdown accounted for). Archive NOT executed; no cleanup done.
- This orchestration terminal state is not by itself a ROM-classification acceptance decision beyond the recorded gates.
Printed to user after round 3 disassembly: ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
Printed to user after round 2 disassembly: ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
Printed to user after round 1 disassembly: ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

## Round 1 disassembly pass (pass-001, 2026-11-30)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Status: incomplete (pass ends at easy-gain exhaustion; every byte has a structural
role, but static code and generic-data claims await commentary/redirect review,
and readable commentary/editorial gates are not yet met).

Game: Cyberball (Jaleco/Tengen, (c)1991 Atari Games), MMC3, 16 x 8 KiB PRG.
Bank model (verified from code + observed contexts): $E3AF (A=n) selects PRG
banks 2n/2n+1 at $8000/$A000 via $E5EB -> $E5B4 (stx $8000 / sta $8001);
banks 14/15 fixed at $C000/$E000. Vectors NMI=$F3BF RESET=$E000 IRQ=$F5AE (RTI).

Totals (internal map, 1092 regions): Code 34261 (Observed 21474, Static 12787),
Data 94949, Padding 1878, Image (CHR ROM) 131072, header 16 (Data).

| Bank | Code | Data | Padding | Unknown | Notes |
|---|---|---|---|---|---|
| hdr | 0 | 16 | 0 | 0 | iNES header |
| 0-2 | 0 | 8192 each | 0 | 0 | 1 KiB nametable+attribute screens (play diagrams) |
| 3 | 0 | 8192 | 0 | 0 | 5 nametables + screen data |
| 4 | 0 | 8192 | 0 | 0 | screen/tile data |
| 5 | 797 | 7395 | 0 | 0 | code $A400-$A586 (observed) |
| 6 | 166 | 7688 | 338 | 0 | PCM player $8006-$80AD; samples from $8200 |
| 7 | 0 | 7752 | 440 | 0 | PCM samples, $FF tail |
| 8 | 166 | 7688 | 338 | 0 | second PCM player copy + samples |
| 9 | 0 | 8168 | 24 | 0 | PCM samples |
| 10 | 3957 | 4235 | 0 | 0 | |
| 11 | 4917 | 2727 | 548 | 0 | |
| 12 | 6997 | 1195 | 0 | 0 | script interpreter jmp ($AD) at $911D |
| 13 | 2685 | 5353 | 154 | 0 | music/sequence-like data |
| 14 | 7419 | 773 | 0 | 0 | fixed |
| 15 | 7157 | 999 | 36 | 0 | fixed, vectors |
| CHR | 0 | 0 (Image 131072) | 0 | 0 | CHR ROM |

Evidence: observed contextual roots (analysis/evidence/round1/observed-contextual-roots.json,
~10.6k contexts, 9.7k unique instructions) from title/menu/options/1P and 2-duel
team select/kickoff/offense+defense play select/live plays; static extension
(seed traversal rejecting any path that hits illegal/BRK/overlap; 0 rejections),
orphan-routine acceptance (+~2.0 KiB, e.g. $8C9B bank12 score/end-of-game logic,
$ED2F/$EEB3/$EF37 fixed-bank routines), generic data by non-code score and
direct table references. Method/scripts: analysis/tools/round1/ (buildmap.py builds the map).
Execution coverage is separate: 21474 bytes observed-executed code.

Verification: checkpoint pass-001 -> analysis/pass-001-verification.json
(ok, byte_identical true; map sha256 6e67cf56...).
Leads: none consumed (none existed); produced L1-L4 (analysis/leads.json).
Toolkit issues: 2 findings (analysis/toolkit-issues.md).


## Round 1 redirect (attempt r1-a, 2026-11-30)

Input checkpoint: pass-001 (maps/current.json unchanged; classification 100.00%,
262160/262160, 0 unknown). Redirect changed research/lead records only (no map, state,
source or ROM edits). Record: analysis/redirect/r1-a/notes.md; handoff
analysis/handoffs/round-1-redirect.md.

- Ready leads for disassembly/commentary: R1-1 (bank 12 $903C-$9044 data inside Static code,
  9 B), R1-2 (bank 11 logo nametable $BD00-$BFFF; 548 B Padding is consumed data), R1-3
  (bank 13 song blocks), R1-4 (pair-5 DefenseFormations tail / BehaviorScriptPtrs / scripts),
  R1-5 (PlayReceiverSlots tail bank 13 $A000-$A013), R1-6 (bank 15 address tables,
  4-byte BgChrPairTable, 16 palettes), R1-7 (SfxScripts), R1-8 (bank 5 nametable tail,
  low), R1-9 (commentary corrections: halftime screen, 6 periods, reserve quarterback),
  R1-10 (3814 B Static code observed executing; provenance upgrade).
- L1 verified at runtime; L2 superseded by R1-7; L3/L4 partly addressed.
- Unknown complement: empty (0 bytes); no unknown ledger groups.
- Gameplay visited this round: period end, halftime, final period + crane + match over +
  title, team-funds upgrade offer, ball explosion, reserve quarterback, attract demo
  (+timeout), 2-TEAM (natural). analysis/scenarios.json.
- Toolkit: TK-002 reconfirmed (traced ~1 fps); no new issues.

## Round 2 disassembly pass (pass-002, 2026-11-30)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Status: pass complete (ready leads consumed); ROM incomplete overall (8964 B code still
Static-only, generic-data roles partly unresolved, commentary must be carried forward).
Input pass-001 (analysis/state.json loaded with map.load; all classifications preserved
except the corrections below). Edits via map.remove/map.annotate (analysis/tools/round2/
build.py + apply.py), then map.validate, map.save analysis/state.json, map.export maps/current.json.

Totals (1266 regions): Code 34252 (Observed 25288, Static 8964), Data 95506,
Padding 1330, Image (CHR) 131072 (header 16 counted in Data).
Changes vs pass-001: Code -9 (R1-1), Padding -548 (R1-2), Data +557; Static->Observed 3814 B (R1-10).

| Bank | Code | Data | Padding | Unknown |
|---|---|---|---|---|
| hdr | 0 | 16 | 0 | 0 |
| 0-4 | 0 | 8192 each | 0 | 0 |
| 5 | 797 | 7395 | 0 | 0 |
| 6 | 166 | 7688 | 338 | 0 |
| 7 | 0 | 7752 | 440 | 0 |
| 8 | 166 | 7688 | 338 | 0 |
| 9 | 0 | 8168 | 24 | 0 |
| 10 | 3957 | 4235 | 0 | 0 |
| 11 | 4917 | 3275 | 0 | 0 |
| 12 | 6988 | 1204 | 0 | 0 |
| 13 | 2685 | 5353 | 154 | 0 |
| 14 | 7419 | 773 | 0 | 0 |
| 15 | 7157 | 999 | 36 | 0 |
| CHR | Image 131072 | | | 0 |

Lead outcomes: R1-1..R1-8 verified and applied; R1-10 verified and applied (provenance);
R1-9 superseded here (commentary-only; passed to commentary). Details in analysis/leads.json.
Gameplay: none run (all milestones already visited; remaining purchase branch small).
Verification: checkpoint pass-002 -> analysis/pass-002-verification.json (ok, byte_identical
true, map sha256 2ef8c71e...). Changed ranges: analysis/evidence/round2/changed-ranges.txt.
Toolkit: no new issues this pass (TK-001..TK-003 unchanged; analysis/toolkit-issues.md).
Handoff: analysis/handoffs/round-2-disassembly.md.

## Round 2 redirect (attempt r2-a, 2026-11-30)

Input checkpoint: pass-002 (classification 100.00%, 262160/262160, 0 unknown) + round-2
commentary source. Research/lead records only (no map, state, source, ROM or toolkit edits).
Record analysis/redirect/r2-a/notes.md; handoff analysis/handoffs/round-2-redirect.md.
- Ready leads: R2-1 (125 B Static->Observed from artificial e9 purchase run), R2-2 (commentary:
  purchase semantics), R2-3 (commentary: $F2 behaviour run = unused ids), R2-4 (static-support
  classes / 24 unreferenced code islands, evidence+commentary), R2-5 (banks 0-5 1 KiB screen
  page split with consumer labels, readability). L3/L4 reviewed, unchanged.
- Structural audit: 0 code->data control conflicts, 0 hidden jsr/jmp in Data; 8199/8964 Static
  bytes statically connected to Observed code; 765 B islands all coherent code.
- Gameplay: upgrade purchase visited (artificial); 1P/championship ending reviewed: none exists.
- Unknown complement: empty. Toolkit: no new issues. Scratch removed; no processes left running.

## Round 3 disassembly pass (pass-003, 2026-11-30)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Status: pass complete (ready leads consumed); ROM incomplete overall (8839 B code still Static-only,
commentary must be carried forward). Input pass-002 (analysis/state.json restored with map.load;
all classifications preserved; no kind changes). Edits: analysis/tools/round3/build.py + apply.py
(map.remove/map.annotate), then map.validate, map.save analysis/state.json, map.export maps/current.json.

Totals (1314 regions): Code 34252 (Observed 25413, Static 8839), Data 95506, Padding 1330,
Image (CHR) 131072 (header 16 counted in Data). Changes vs pass-002: Static->Observed 125 B (R2-1);
no byte changed kind.

| Bank | Code | Data | Padding | Unknown |
|---|---|---|---|---|
| hdr | 0 | 16 | 0 | 0 |
| 0-4 | 0 | 8192 each (8 x 1 KiB NtPage* each) | 0 | 0 |
| 5 | 797 | 7395 | 0 | 0 |
| 6 | 166 | 7688 | 338 | 0 |
| 7 | 0 | 7752 | 440 | 0 |
| 8 | 166 | 7688 | 338 | 0 |
| 9 | 0 | 8168 | 24 | 0 |
| 10 | 3957 | 4235 | 0 | 0 |
| 11 | 4917 | 3275 | 0 | 0 |
| 12 | 6988 | 1204 | 0 | 0 |
| 13 | 2685 | 5353 | 154 | 0 |
| 14 | 7419 | 773 | 0 | 0 |
| 15 | 7157 | 999 | 36 | 0 |
| CHR | Image 131072 | | | 0 |

Lead outcomes: R2-1 verified/applied (125 B Static->Observed, artificial e9, 5 regions split);
R2-4 verified/applied (evidence text on 24 island regions; correction: $92FB is an SfxScripts
handler target and $F5AE the IRQ vector target, so 22 islands / 743 B are truly unreferenced);
R2-5 verified/applied (47 x 1 KiB NtPage* screen pages in banks 0-5, all with a consumer);
R2-2, R2-3 commentary-only, passed to commentary. Details analysis/leads.json.
Gameplay: none run (all milestones visited/unavailable; analysis/scenarios.json).
Verification: checkpoint pass-003 -> analysis/pass-003-verification.json (ok, byte_identical true,
map sha256 5d50f0ad...). Changed ranges: analysis/evidence/round3/changed-ranges.txt.
Toolkit: no new issues (TK-001..TK-003 unchanged; analysis/toolkit-issues.md).
Handoff: analysis/handoffs/round-3-disassembly.md.

## Round 3 redirect (attempt r3-a, 2026-11-30)

Input checkpoint pass-003 (maps/current.json == maps/pass-003.json, verified, byte-identical) plus
round-3 commentary. ROM classification: 100.00% (262160 / 262160; 0 unknown; Code 34252 =
Observed 25413 / Static 8839, Data 95506, Padding 1330, CHR 131072). No map/state/source/ROM/toolkit
edits. Methods: static timing of the sfx-2 script vs its only starter plus two bounded natural
(no-patch, no-input) runs from duel_start.snap (sfx2.py, sfx2b.py); interpreter PC-advance contract for
behavior scripts; programmatic check of map evidence vs commentary dnotes.
Outcomes: R3-1 (sfx effect 2 cut off before $92FB), R3-2 (ids $8D-$96: no fall-through, $F1 terminal),
R3-3 (40 map Data regions with stale generic evidence) - all ready, low, text/evidence-only.
Terminal rejection review in analysis/redirect/r3-a/notes.md: no structural avenue remains.
Recommendation: terminate redirect cycling; go to final editorial audit (apply R3-1..R3-3 there).
Handoff: analysis/handoffs/round-3-redirect.md. Server stopped; scratch removed.

## Round 4 disassembly pass (pass-004, 2026-11-30; final-acceptance preparation)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Status: pass complete (only ready map lead R3-3 applied); ROM overall still pending final editorial
audit (commentary). Input pass-003 (analysis/state.json restored with map.load; classifications
preserved). Kinds unchanged: Code 34252 (Observed 25413 / Static 8839), Data 95506, Padding 1330,
CHR Image 131072; per-bank counts identical to the pass-003 table above (no kind/bound change).
Lead R3-3 verified/applied: 40 unlabeled Data regions (9223 B) with stale pass-001 "role/format not
further resolved" evidence now carry a map label (region-start commentary data label; new name
PlaySelectHeadingTexts for 111433 / bank 13 $B339, which had none) and role evidence citing the
consumer routines in commentary/source/game.asm and internal sub-table offsets. Same offset/length/
kind/provenance/confidence (diff of maps checked: only label/evidence changed on 40 regions).
39 of the new map labels equal commentary `data` labels at the same physical start -> commentary
must drop those 39 `data` lines (and register them in annotate.py MAPLABELS); list in
analysis/evidence/round4/r3-3-labels.txt. R3-1/R3-2 left for commentary. Gameplay: none needed.
Verification: checkpoint pass-004 -> analysis/pass-004-verification.json (ok, byte_identical true,
map sha256 4de09ec8...). Tools analysis/tools/round4/. Toolkit: no new issues (TK-001..TK-003;
analysis/toolkit-issues.md). Handoff: analysis/handoffs/round-4-disassembly.md. Server stopped.

## Round 4 commentary (final acceptance)
Status: COMPLETE. Round-3 commentary preserved at analysis/round-3/; fresh pass-004 baseline
prepared and all names/comments/review carried by physical range (39 duplicate data labels
dropped). Applied R3-1/R3-2 (leads -> applied), decoded PlaySelectHeadingTexts, symbolized the
last 5 numeric operands, replaced 45 stale raw-address aliases in prose, kept tentative meanings
explicit. `commentary.py audit`: ok, byte_identical, 1314 regions / 1475 units reviewed,
editorial_audit reviewed; reading copy refreshed. Handoff: analysis/handoffs/round-4-commentary.md.
