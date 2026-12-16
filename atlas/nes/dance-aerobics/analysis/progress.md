# Disassembly progress

Current state: user-authorized batch exception applied after the round-3 terminal-incomplete handoff
(see "Manual residual fallback" below). Map pass-004 has 0 unknown bytes, of which 2 bytes are a
user-directed Manual generic-Data fallback (NOT evidence-backed). Final commentary, final review and strict
editorial audit passed on pass-004; archive-options.json prepared (no archive run). Final handoff:
analysis/handoffs/final-fallback.md.

## Coordinator log (goal.md orchestration)

Coordinator keeps only phase summaries here; phase workers append their own
detailed sections and compact handoffs (analysis/handoffs/round-NNN-<phase>.md).

| Round | Phase | Status | Input checkpoint | Output checkpoint | Classification | Handoff |
|---|---|---|---|---|---|---|
| 1 | disassembly | done (incomplete per prompt) | (none; fresh workspace) | pass-001 (byte-identical) | 99.99% (98307/98320; 13 unknown) | analysis/handoffs/round-001-disassembly.md; leads produced L001-L007 |
| 1 | commentary | complete (242/242 regions reviewed; verify byte-identical) | pass-001 | commentary/source/game.asm (reading copy commentary/reading-after.asm) | 99.99% unchanged | analysis/handoffs/round-001-commentary.md |
| 1 | redirect | done: recommend another cycle (a) | pass-001 + round-1 commentary | attempt analysis/redirect/r1-a1/ (map unchanged) | ready leads L001, L002a (+11 bytes), L004, L005, L008; residual $AEA2,$F858 with rejection review | analysis/handoffs/round-001-redirect.md |
| 2 | disassembly | done (incomplete: 2 unknown) | pass-001 | pass-002 (byte-identical) | 100.00% (98318/98320; 2 unknown: $AEA2, $F858) | analysis/handoffs/round-002-disassembly.md; L001,L002a,L004,L005 verified; none produced |
| 2 | commentary | complete (244/244 reviewed; verify byte-identical; round-1 preserved in analysis/round-1/) | pass-002 | commentary/source/game.asm | 100.00% (2 unknown) | analysis/handoffs/round-002-commentary.md; L008 verified |
| 2 | redirect | done: recommend cycle (a) for L009 | pass-002 + round-2 commentary | attempt analysis/redirect/r2-a1/ (map unchanged) | ready L009 (map evidence-text fix RoutineCounts/MoveList_L3); L010 doc-only; residual $AEA2,$F858 rejection review re-done — coordinator reviewed: sound (no discriminating test; ambiguity material) | analysis/handoffs/round-002-redirect.md |
| 3 | disassembly | done (incomplete: 2 unknown) | pass-002 | pass-003 (byte-identical; evidence-text only change) | 100.00% (98318/98320; 2 unknown) | analysis/handoffs/round-003-disassembly.md; L009 verified |
| 3 | commentary | complete (244/244 reviewed; verify byte-identical; round-2 preserved in analysis/round-2/) | pass-003 | commentary/source/game.asm | 100.00% (2 unknown) | analysis/handoffs/round-003-commentary.md |
| 3 | redirect | done: terminal incomplete (c) | pass-003 + round-3 commentary | analysis/redirect/r3-a1/ (map unchanged) | 100.00% (98318/98320; 2 unknown) | analysis/handoffs/round-003-redirect.md; no ready leads |
| final | manual fallback (user-authorized) | done | pass-003 | pass-004 (byte-identical) | 0 unknown: 98318 evidence-backed + 2 Manual fallback | this file, section 'Manual residual fallback' |
| final | final-commentary + audit | done: audit passed (244/244 regions, 484/484 units, editorial_audit true, byte-identical; coordinator re-ran audit: same) | pass-004 | commentary/source/game.asm (round-3 copy at analysis/round-3/) | proven 98318/98320 + 2 Manual fallback | analysis/handoffs/final-commentary.md, analysis/handoffs/final-fallback.md |

## Round 1 disassembly (2026-11-30)

Baseline created this round: maps/baseline.json, generated/baseline (verified byte-identical; raw only).
Map rebuilt through map.annotate by analysis/tools/annotate.py (239 regions, 0 rejected), validated,
saved to analysis/state.json and exported to maps/current.json (identical internal/portable JSON).

ROM classification: 99.99% (98307 / 98320 bytes classified; 13 bytes unknown).

By kind: Code 9435 (Observed 7207, Static 2228), Data 34123, Padding 21981, Image (CHR) 32768.

| Range | Classified | Unknown |
|---|---|---|
| iNES header | 16 | 0 |
| PRG bank 0 | 8192 | 0 |
| PRG bank 1 | 8192 | 0 |
| PRG bank 2 | 8192 | 0 |
| PRG bank 3 | 8180 | 12 |
| PRG bank 4 | 8192 | 0 |
| PRG bank 5 | 8192 | 0 |
| PRG bank 6 | 8192 | 0 |
| PRG bank 7 | 8191 | 1 |
| CHR ROM | 32768 | 0 |

Unknown bytes: file 0x6EAE-0x6EB2 ($AE9E, 5), 0x715E-0x7164 ($B14E, 7), 0xF868 ($F858, 1) — leads L002/L001/L003.

Evidence: bank-aware static traversal (reset/NMI vectors, task table $FBCC, 10 bounded RTS-dispatch
tables) united with observed instruction fetches from traced scenarios (3543 ROM instruction starts;
every observed start is also statically reached; no boundary conflicts; all observed CPU addresses
match the canonical view). Three caller-less routines classified Static by structure ($FD41, $F99A,
$FA5B). Data regions each cite consumers or uniform/visibly non-instruction content
(analysis/tools/regions_data.py, analysis/investigation.md). Execution coverage (observed code
7207 bytes) is separate from classification.

Scenarios (analysis/scenarios.json; logs analysis/evidence/round-001/): boot/title, menu, Dance
Aerobics warm-up and judged phase (Power Pad injected/autoplay, artificial), pause/abort, mistakes
path, Pass Stamp to level 8 (natural shortcut), bad stamp, Pad Antics x3, Studio 5/20, artificial
ending via `$28`=1 at level 8 ("RELAX AND ENJOY.").

Leads: none consumed (fresh workspace); produced L001-L007 (analysis/leads.json).

Verification: `python3 run.py checkpoint pass-001` -> ok, byte_identical true
(analysis/pass-001-verification.json, maps/pass-001.json, generated/pass-001,
map sha256 e21613d3084277d407ecad89f1ec0e8fa690e0ccb9e706d16eb7ec61cf7b99c3).

Toolkit: 3 findings in analysis/toolkit-issues.md (TK-001 confirmed bug: NES emulator.input ignores
button/pressed; TK-002 missing feature: MMC1 static discovery stops at every JSR/indexed store;
TK-003 missing feature: tracing slows emulation ~12x). None blocking.

Status: incomplete (13 bytes unknown; Static code and generic data await commentary/redirect review).

## Round 1 commentary (2026-11-30)

- Prepared commentary/ from pass-001; full readability pass over all classified source
  (labels, symbols, routine/format comments, scoped RAM aliases). Fresh verify byte-identical;
  reading copy commentary/reading-after.asm refreshed. review.json: 242/242 regions reviewed,
  477 units; editorial audit pending (final acceptance).
- Classification unchanged (99.99%). New structural evidence for L001 ($B14E return
  continuation) and L002 ($AE9E-$AEA1 sprite piece) recorded for redirect.
- Handoff: analysis/handoffs/round-001-commentary.md; uncertainties: commentary/uncertainties.md.

## Round 1 redirect (2026-11-30, attempt r1-a1)

- Input pass-001 + round-1 commentary; map/source unchanged (research only). Attempt dir
  analysis/redirect/r1-a1/; handoff analysis/handoffs/round-001-redirect.md.
- L001 $B14E-$B154 observed executing (handler RTS continuation, banks [2,3,6,7]) -> ready.
  L002a $AE9E-$AEA1 consumer reads confirmed (WritePiece +0..+3) -> ready; $AEA2 and L003 $F858
  have no reference/read/fetch -> blocked with rejection review (2 bytes).
- Gameplay: natural level clear (level 1), fail path, Select-as-pass, ending "AEROBIC SUPERSTAR
  CROWN" and return to title visited (scenarios.json). Class ends at move-list end; RoutinesLeft is display-only.
- Ready: L001, L002a, L004 (309 new observed starts, provenance), L005 (RoutineCounts/move-list
  split), L008 (commentary corrections incl. menu mapping). Verified: L006, L007. Toolkit: TK-004 added.
- Recommendation: (a) disassembly -> commentary -> redirect cycle (expected 2 unknown bytes left).

## Round 2 disassembly (2026-11-30)

Input pass-001 (state.json restored with map.load; byte-identical to pass-001). Map rebuilt
deterministically by analysis/tools/annotate.py with (a) regions_data.py extended (L002a, L005 split)
and (b) scratch/observed.json = analysis/redirect/r1-a1/observed_merged.json (L001, L004; copy kept
in analysis/evidence/round-002/observed.json). 242 regions, 0 rejected; map.validate ok; no
previously classified byte lost or changed kind (only 626 Code bytes Static -> Observed).
Checkpoint pass-002: generate + verify byte_identical true (map sha256 779fda29782a5309f8c024d2c385a64a31726e940f70e65087786f4fe84d21bb;
analysis/pass-002-verification.json). analysis/state.json == maps/current.json.

ROM classification: 100.00% (98318 / 98320 bytes classified; 2 bytes unknown).

Not complete: 2 bytes remain unknown (a rounded 100.00% is not completion).
By kind: Code 9442 (Observed 7840, Static 1602), Data 34127, Padding 21981, Image (CHR) 32768.

| Range | Classified | Unknown |
|---|---|---|
| iNES header | 16 | 0 |
| PRG bank 0 | 8192 | 0 |
| PRG bank 1 | 8192 | 0 |
| PRG bank 2 | 8192 | 0 |
| PRG bank 3 | 8191 | 1 |
| PRG bank 4 | 8192 | 0 |
| PRG bank 5 | 8192 | 0 |
| PRG bank 6 | 8192 | 0 |
| PRG bank 7 | 8191 | 1 |
| CHR ROM | 32768 | 0 |

Unknown: file 0x6EB2 ($AEA2, bank 3) and 0xF868 ($F858, bank 7); single $60 bytes, kept unknown
per the round-1 redirect rejection review (no new evidence).

Lead outcomes: L001 verified (+7, Code/Observed, $B14E-$B154 banks [2,3,6,7], merged into the
observed region at file 0x700F); L002a verified (+4, Data/Static PadMarkerSprite $AE9E-$AEA1);
L004 verified (626 bytes Static -> Observed; 1602 Static code bytes remain, incl. caller-less
$FD41/$F99A/$FA5B); L005 verified for MoveListPtr/RoutineCounts/MoveList_L0..L11 (readability,
no byte gain); L008 left for commentary; L002b/L003 remain blocked. No gameplay this pass (round-1
redirect already reached level-1 natural clear and the ending; no lead needs new runtime evidence).
Toolkit: no new toolkit issues found this pass (analysis/toolkit-issues.md TK-001..TK-004 unchanged).
Handoff: analysis/handoffs/round-002-disassembly.md.

## Round 2 commentary

Complete current-source readability on pass-002 (map changed: round-1 commentary preserved at
analysis/round-1/, fresh baseline, names/comments carried by address via cm_build.py/cm_notes.txt).
244/244 scaffold entries reviewed (31 re-reviewed), 484 units; L008 corrections applied (lead verified);
SetStateFromA/PadMarkerSprite/move-list headers added; $AEA2/$F858 explained as unknown.
verify byte_identical true; reading copy refreshed. Classification unchanged (2 unknown bytes).
Handoff: analysis/handoffs/round-002-commentary.md.

## Round 2 redirect

Attempt analysis/redirect/r2-a1/ on pass-002 (map unchanged). Re-reviewed the $AEA2/$F858 rejection
(new whole-PRG reference rescan and $60-context survey): still materially ambiguous, kept unknown.
Confirmed Level 3 runs 16 routines over a 2-move list (ClassRepeat) by natural play -> ready lead L009
(map evidence-text correction, needs disassembly; no byte change). L010 verified (MoveVariantPtrs[0]
not read at class end). Recommendation (a): one cycle for L009. Handoff: analysis/handoffs/round-002-redirect.md.

## Round 3 disassembly

Input pass-002 (analysis/state.json restored, sha256 779fda29..., byte-identical). One pass consuming
ready lead L009 (map evidence-text correction). No gameplay (no lead needs new runtime evidence;
redirect r2-a1 already ran natural Level 3). Rebuild: analysis/tools/annotate.py (242 regions, 0 rejected,
validate ok) with scratch/observed.json = analysis/evidence/round-002/observed.json; saved to
analysis/state.json and exported to maps/current.json (identical, map sha256 79432647...).
Diff vs pass-002: exactly two evidence strings (RoutineCounts file 0x6C17, MoveList_L3 file 0x6C2B);
0 byte, kind, provenance or boundary changes. Checkpoint pass-003: validate ok, verify ok,
byte_identical true (analysis/pass-003-verification.json).

ROM classification: 100.00% (98318 / 98320 bytes classified; 2 bytes unknown).

| Range | Classified | Unknown |
|---|---|---|
| iNES header | 16 | 0 |
| PRG bank 0 | 8192 | 0 |
| PRG bank 1 | 8192 | 0 |
| PRG bank 2 | 8192 | 0 |
| PRG bank 3 | 8191 | 1 |
| PRG bank 4 | 8192 | 0 |
| PRG bank 5 | 8192 | 0 |
| PRG bank 6 | 8192 | 0 |
| PRG bank 7 | 8191 | 1 |
| CHR ROM | 32768 | 0 |

By kind: Code 9442 (Observed 7840 / Static 1602), Data 34127, Padding 21981, Image 32768 (unchanged).
Unknown: file 0x6EB2 ($AEA2, bank 3) and 0xF868 ($F858, bank 7); kept unknown per the round-2 redirect
rejection review (no new evidence). Status: incomplete (2 unknown bytes).

Lead outcomes: L009 verified (RoutineCounts/MoveList_L3 evidence now states Level 3 = 8 x length via
ClassRepeat[6]=$80, citing r2-a1 exp2.log); L010 documentation-only, no map change (commentary);
L002b/L003 remain blocked; none produced. Toolkit: no new toolkit issues found
(analysis/toolkit-issues.md TK-001..TK-004 unchanged). Handoff: analysis/handoffs/round-003-disassembly.md.

## Round 3 commentary

Status: complete (current-source readability); final editorial audit not run (reserved). Input pass-003
(map changed, evidence text only); round-2 commentary preserved at analysis/round-2/; fresh baseline
prepared and source regenerated by cm_build.py (identical to round 2 except L010 tentative wording in
MoveListPtr/MoveVariantPtrs headers). review.json 244/244 reviewed, 484 units; 2 affected entries
(RoutineCounts, MoveList_L3) re-reviewed. Verify byte_identical true; reading copy refreshed.
Classification unchanged: 100.00% (98318/98320; unknown $AEA2, $F858). Handoff:
analysis/handoffs/round-003-commentary.md.

## Round 3 redirect

Status: terminal incomplete (recommended). Input pass-003 (sha256 79432647..., unchanged). No ready leads;
leads.json round-3 redirect pass appended (empty). Static re-check in analysis/redirect/r3-a1/notes.md found no
new evidence; round-2 rejection review reused, extended with the PadMarkerSprite terminator check. Residual
unknowns: $AEA2 (file 0x6EB2, PRG3) and $F858 (file 0xF868, PRG7). Gameplay milestones incl. ending visited;
remaining deferred items have no structural prospect. Termination is not whole-ROM completion.
Handoff: analysis/handoffs/round-003-redirect.md.

## Manual residual fallback (user-authorized batch exception, 2026-11-30)

Authorization: the batch user explicitly authorized, for at most 10 residual bytes only, marking the
remaining unknown bytes as generic Data with unknown meaning and Manual provenance, overriding the
workspace rule that would otherwise require further structural proof. This is a user-directed
fallback, NOT an observed or statically proven data role, and NOT evidence-backed classification.

- Complement re-verified first from analysis/state.json (pass-003, sha256 79432647...): exactly 2 unknown bytes,
  file 0x6EB2 (offset 28338, $AEA2 PRG bank 3) and file 0xF868 (offset 63592, $F858 fixed PRG bank 7); both
  match the batch's validated list (2 <= 10).
- Prior ambiguity (preserved, unchanged): each is a lone $60 byte. $AEA2 follows PadMarkerSprite ($AE9E-$AEA1,
  4-byte record read exactly at +0..+3) and precedes observed code $AEA3; $F858 follows the observed RTS at $F857
  and precedes observed code $F859. Rejection reviews (analysis/handoffs/round-001/002/003-redirect.md;
  r1-a1 run5.out, r2-a1 refscan.out/survey60.out, r3-a1 notes.md) found no reference, read or fetch; a leftover
  RTS and a stray data byte predict identical observations, so code vs data stayed materially ambiguous.
  Leads L002b/L003 keep that evidence status.
- Action: map.annotate on the loaded pass-003 map: two 1-byte regions kind Data, provenance Manual,
  confidence 1.0, no label, evidence text stating the user-directed fallback (analysis/tools/fallback_residual.py;
  specs also appended to regions_data.py via fallback_residual_specs.py so a rebuild reproduces them).
  No ROM bytes modified (input/game.nes sha256 76d5d11f... unchanged).
- map.validate ok; map.save analysis/state.json; map.export maps/current.json (identical,
  sha256 31e926714ed4c5fa456a96ad3bc9509b490de94705d455aab3c1223f359f2a00). 244 regions.
- Checkpoint pass-004: `python3 run.py checkpoint pass-004` -> ok, byte_identical true
  (maps/pass-004.json, generated/pass-004, analysis/pass-004-verification.json).

Classification after fallback: 98320 / 98320 bytes have a region; 0 unknown.
- Evidence-backed (Observed/Static): 98318 bytes (99.998%): Code 9442 (Observed 7840, Static 1602),
  Data 34127, Padding 21981, Image 32768.
- Manual user-directed fallback (meaning unknown, not evidence-backed): 2 bytes (Data/Manual).
Reported separately: proven classification remains 98318/98320; the 2 fallback bytes are not proven.

## Final commentary and audit

Status: complete; strict editorial audit PASSED. Input pass-004 (sha256 31e92671...); round-3 commentary
preserved at analysis/round-3/; fresh baseline prepared; names/comments/review carried by physical range via
cm_build.py/cm_notes.txt and cm_review.py. The two fallback bytes ($AEA2 file 0x6EB2, $F858 file 0xF868) are
presented as unlabeled 1-byte generic data of unknown meaning, explicitly user-directed and not evidence-backed
(may be leftover RTS). Final editorial fixes: BlinkStep mode, ColdStart clear range, 15 data-structure headers,
~20 entry-point headers, review unit summaries. review.json 244/244 entries, 484/484 units reviewed;
editorial_audit reviewed. `commentary.py audit` -> ok, byte_identical true, reviewed_regions 244, reviewed_units
484; reading copy refreshed. Handoff: analysis/handoffs/final-commentary.md.

## Coordinator final acceptance (2026-11-30)
Independent re-run of `commentary.py --json audit`: ok, byte_identical true, reviewed_regions 244, reviewed_units 484,
editorial_audit true. state.json == current.json (31e92671...); input/game.nes unchanged. archive-options.json updated
(final docs incl. final-fallback.md/final-commentary.md/round-3 copies; round-3 instruction copies omitted; every
analysis/commentary Markdown accounted for; final_fallback record). No archive, cleanup or publication run.
Proven classification 98318/98320 (99.998%); 2 bytes user-directed Manual fallback (meaning unknown).
