# Disassembly progress

Workspace initialized. Baseline and classification had not run before round 1.

## Coordinator log

Coordinator: goal.md sequential phases (disassembly -> commentary -> redirect).
Phase handoffs live in analysis/handoffs/round-NNN-<phase>.md.

| Round | Phase | Status | Input checkpoint | Output checkpoint | Handoff | Leads consumed/produced | Outcome |
|---|---|---|---|---|---|---|---|
| 1 | disassembly | complete pass (ROM incomplete) | baseline | pass-001 (verified byte-identical) | analysis/handoffs/round-001-disassembly.md | produced L-R1-001..010 | 99.37% classified, 1652 B unknown |
| 1 | commentary | complete (all banks readable; verify byte-identical; audit pending final) | pass-001 | commentary/verification.json | analysis/handoffs/round-001-commentary.md | produced L-C1-001..003 | readability complete |
| 1 | redirect | complete (attempt r1-a) | pass-001 + commentary | - (no map change) | analysis/handoffs/round-001-redirect.md | updated L-R1-001/002/003/005/007/010, L-C1-001..003; produced L-RD1-001..004 | next: disassembly round 2 (+1651 B proposed) |
| 2 | disassembly | complete pass (ROM incomplete, 1 B unknown) | pass-001 | pass-002 (verified byte-identical) | analysis/handoffs/round-002-disassembly.md | consumed L-RD1-001..004 (verified/partial), L-R1-009 attempted; produced L-R2-001..003 | 100.00% displayed, 262159/262160 classified, 1 B unknown |
| 2 | commentary | complete (all classified source readable; verify byte-identical; audit pending final) | pass-002 | commentary/verification.json | analysis/handoffs/round-002-commentary.md | produced L-C2-001..002 | readability complete; round-1 commentary preserved in analysis/round-1/ |
| 2 | redirect | complete (attempt r2-a) | pass-002 + commentary r2 | - (no map change) | analysis/handoffs/round-002-redirect.md | updated L-R2-001 (blocked, rejection review), L-R2-002 (partial), L-R2-003/L-C2-002/L-R1-009 (resolved), L-C2-001 (deferred); produced L-RD2-001..002 | next: disassembly round 3 (0 B classification; 72 regions/3562 B Static->Observed); 1 B residual $8E6E |
| 2 | coordinator review | accepted r2-a rejection review for $8E6E (evidence-policy.md:77; refscan incl. RTS-trick words, no fetch) | - | - | - | - | $8E6E residual accepted unless new evidence class |
| 3 | disassembly | complete pass (ROM incomplete, 1 B unknown) | pass-002 | pass-003 (verified byte-identical) | analysis/handoffs/round-003-disassembly.md | consumed L-RD2-001 (verified); updated L-R2-001/L-R2-002; L-RD2-002 left ready for commentary | 100.00% displayed, 262159/262160 classified, 1 B unknown; 74 regions/3587 B Static->Observed (artificial) |
| 3 | commentary | complete (all classified source readable; verify byte-identical; audit pending final) | pass-003 | commentary/verification.json | analysis/handoffs/round-003-commentary.md | consumed L-RD2-002 (all 7 items) | readability complete; boss state names corrected (all 7 bosses); round-2 commentary preserved in analysis/round-2/ |
| 3 | redirect | complete (attempt r3-a) | pass-003 + commentary r3 | - (no map change) | analysis/handoffs/round-003-redirect.md | updated L-R2-001 (no fetch; residual reaffirmed), L-R2-002/L-C2-001/L-R1-008 (deferred), L-R1-004 (superseded); produced L-RD3-001..002 | next: disassembly round 4 (0 B classification; 38 regions/2325 B Static->Observed; boss C/D exit commentary); 1 B residual $8E6E |
| 4 | disassembly | complete pass (ROM incomplete, 1 B unknown) | pass-003 | pass-004 (verified byte-identical) | analysis/handoffs/round-004-disassembly.md | consumed L-RD3-001 (verified); L-RD3-002 left ready for commentary | 100.00% displayed, 262159/262160 classified, 1 B unknown; 38 regions/2325 B Static->Observed (artificial) |
| 4 | commentary | complete (all classified source readable; verify byte-identical; audit pending final) | pass-004 | commentary/verification.json | analysis/handoffs/round-004-commentary.md | consumed L-RD3-002 | readability complete; boss B/C/D exit results recorded; round-3 commentary preserved in analysis/round-3/ |
| 4 | redirect | complete (attempt r4-a) | pass-004 + commentary r4 | - (no map change) | analysis/handoffs/round-004-redirect.md | updated L-R2-001 (reopened: corrected premise), L-R2-002/L-C2-001/L-R1-008 (deferred, unchanged); produced L-RD4-001 | next: disassembly round 5 (review 1 B $8E6E as Static Code; if rejected, terminal incomplete) |
| 4 | coordinator review | r4-a proposal L-RD4-001 inspected: corrected filler premise is new combined evidence, but evidence-policy.md:77 tension -> independent disassembly review required | - | - | - | - | send to round 5 disassembly |
| 5 | disassembly | complete pass (ROM incomplete, 1 B unknown; terminal residual) | pass-004 | pass-005 (verified byte-identical) | analysis/handoffs/round-005-disassembly.md | reviewed L-RD4-001 (REJECTED: branch targets first RTS, idiom counter-indicated; evidence-policy.md:77); L-R2-001 blocked | 100.00% displayed, 262159/262160 classified, 1 B unknown ($8E6E); no map change |
| 5 | commentary | complete (all classified source readable; verify byte-identical; audit pending final) | pass-005 (== pass-004) | commentary/verification.json | analysis/handoffs/round-005-commentary.md | recorded L-RD4-001 rejection (no classification change) | readability complete; $8E6E note + uncertainties updated; baseline unchanged, existing commentary resumed |
| 5 | redirect | not launched: premises unchanged since r4-a (which pre-declared terminal on rejection); coordinator reused sound review | pass-005 | - | analysis/handoffs/final-terminal.md | - | - |
| 5 | coordinator terminal | TERMINAL INCOMPLETE: 262159/262160 classified, residual bank 2 $8E6E (phys 20094); commentary complete + verified; editorial audit pending final acceptance; archive-options.json written (archive not executed) | pass-005 | pass-005 | analysis/handoffs/final-terminal.md | L-RD4-001 rejected, L-R2-001 blocked | ROM classification NOT complete |

Current: terminal handoff reached (incomplete). See analysis/handoffs/final-terminal.md.


## Round 1 disassembly (2026-11-29/30)

Status: pass complete, ROM incomplete. Checkpoint **pass-001** (maps/pass-001.json, generated/pass-001,
analysis/pass-001-verification.json): map.validate OK, byte_identical true, map sha256
005fd5d45a6ef49d632c4c68f7174d7c185eedcc443d489ab3a704eaddbc571c. Baseline created (maps/baseline.json,
generated/baseline, verified byte-identical).

ROM classification: 99.37% (260508 / 262160 bytes classified; 1652 bytes unknown).

Game: Cross Fire (Kyugo 1990), MMC3, PRG mode 0 throughout ($C000=bank14, $E000=bank15 fixed;
$8000/$A000 = pair $33/$33+1 via stubs $DFFC/$DFFE/$E003..$E026). Cooperative task scheduler at
$C0DF (task table $D3+8n, entry/bank via $24/$25/$26 + JSR $C089, yield JSR $C0A6).

| Bank | Code (observed) | Code (static) | Data | Unknown |
|---|---|---|---|---|
| hdr | - | - | 16 | 0 |
| 0 | 3949 | 3047 | 968 | 228 |
| 1 | 1972 | 3010 | 3090 | 120 |
| 2 | 2492 | 862 | 4778 | 60 |
| 3 | 0 | 0 | 8192 | 0 |
| 4 | 0 | 0 | 8192 | 0 |
| 5 | 0 | 318 | 7787 | 87 |
| 6 | 3372 | 166 | 4587 | 67 |
| 7 | 663 | 21 | 7422 | 86 |
| 8 | 0 | 0 | 8192 | 0 |
| 9 | 0 | 1281 | 6811 | 100 |
| 10 | 590 | 3985 | 3296 | 321 |
| 11 | 0 | 4440 | 3377 | 375 |
| 12 | 456 | 615 | 7095 | 26 |
| 13 | 0 | 0 | 8192 | 0 |
| 14 | 4261 | 1584 | 2289 | 58 |
| 15 | 4091 | 2276 | 1707 (incl. vectors) | 124 |
| CHR | - | - | 131072 (Image) | 0 |

Totals: Code 43451, Data 85985 (incl. header/vectors), Image 131072; 1282 regions. Execution coverage
(separate metric): 15,518 unique observed (offset, cpu, context) opcode roots in analysis/observed/roots.json.

Evidence/method: observed fetches (scenarios S01-S08 in analysis/scenarios.json) seeded a local
bank-aware recursive descent (analysis/tools/sa2.py, sa_run.py) that follows JSR fall-through, task
entries, inline dispatch tables after JSR $F73E and JMP ($0134) tables whose words end exactly at the
lowest handler. Residual gaps: generic Data by non-instruction content (>=15 invalid/BRK per 100 B
linear sweep, code-like islands excluded) or uniform runs; anchored coherent routines promoted to Static
code (33 regions, "unreferenced routine"). All regions went through map.annotate (tag "[auto-sa]").
Leads produced: L-R1-001..L-R1-010 (analysis/leads.json). Handoff: analysis/handoffs/round-001-disassembly.md.
Toolkit issues: TK-001..TK-004 (analysis/toolkit-issues.md), none blocking.

## Round 1 commentary (2026-11-30)

Status: complete (current-source readability); input pass-001. commentary/ prepared from the
verified checkpoint; source generated by the local overlay (commentary/tools/annot.py,
commentary/annotations/*.txt). All banks labelled/commented; 62 unknown ranges annotated;
review.json 1344/1344 entries reviewed (781 units), editorial audit pending. Fresh verify:
byte_identical=true (commentary/verification.json); reading copy commentary/reading-after.asm.
Classification unchanged (99.37%). New leads L-C1-001..003. Handoff:
analysis/handoffs/round-001-commentary.md.

## Round 1 redirect (2026-11-30)

Attempt analysis/redirect/r1-a (input pass-001, map unchanged). Every one of the 62 unknown ranges got an
evidence-linked disposition (unknown-ledger.json): 592 B code, 1059 B data, 1 B kept unknown (bank2 $8E6E).
KindInitTable (bank2 $904A) identified as caller of boss/bank-1 inits; boss spawn records located; boundary
errors found in classified code (52 B Code->Data). Bosses C and D visited via a spawn-list column jump
(artificial position; traced). Ready leads L-RD1-001..004. Handoff: analysis/handoffs/round-001-redirect.md.

## Round 2 disassembly (2026-11-30)

Status: pass complete, ROM incomplete (1 byte unknown). Input pass-001 (analysis/state.json restored with map.load).
Checkpoint **pass-002** (maps/pass-002.json, generated/pass-002, analysis/pass-002-verification.json): map.validate OK,
byte_identical true, map sha256 2c4a12c22a7e92d54df94cee3067bd7981a4bd5e81f0acf9f8d050a939b97de6.

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

(100.00% is rounded; one unknown byte remains, so the ROM is not complete.)

| Bank | Code (observed) | Code (static) | Data | Unknown |
|---|---|---|---|---|
| hdr | 0 | 0 | 16 | 0 |
| 0 | 3998 | 3085 | 1109 | 0 |
| 1 | 2092 | 2890 | 3210 | 0 |
| 2 | 2555 | 813 | 4823 | 1 |
| 3 | 0 | 0 | 8192 | 0 |
| 4 | 0 | 0 | 8192 | 0 |
| 5 | 0 | 373 | 7819 | 0 |
| 6 | 3372 | 166 | 4654 | 0 |
| 7 | 663 | 80 | 7449 | 0 |
| 8 | 0 | 0 | 8192 | 0 |
| 9 | 0 | 1269 | 6923 | 0 |
| 10 | 1253 | 3370 | 3569 | 0 |
| 11 | 488 | 4078 | 3626 | 0 |
| 12 | 466 | 605 | 7121 | 0 |
| 13 | 0 | 0 | 8192 | 0 |
| 14 | 4314 | 1589 | 2289 | 0 |
| 15 | 4307 | 2165 | 1720 (incl. vectors) | 0 |
| CHR | - | - | 131072 (Image) | 0 |

Totals: Code 43991 (23508 observed-provenance, 20483 static), Data 87096, Image 131072; 1348 regions.
Remaining unknown: bank 2 $8E6E (physical offset 20094, 1 byte; lone RTS, L-R2-001).

Work done:
- L-RD1-002 boundary corrections (52 B Code->Data): EnemyShotHandlers $8A70-$8A7F + handler code $8A80; byte table
  $8C21-$8C2A + BossB_Init $8C2B; bank-9 data extended to $B737 + BossA_Init $B738; bank-10 $8EF6-$8F56 one Data block
  (colours + boss B wreck object script).
- L-RD1-001: 61 unknown ranges annotated (592 B code, 1059 B data) after d65 spot-checks of every G3/G5 code entry/end
  (structural claims only, reachability unresolved where no caller). Script analysis/tools/r2_apply.py.
- L-RD1-003: 16 "unreferenced routine" regions re-annotated with their table references (KindInitTable, ShotHandlerTable,
  SoundCommandTable, stub $F401); boss far stubs labelled.
- Gameplay: boss B reached (column 122, S15), boss E (helicopter, round 4) reached via player-state edit (S14); A/F/G
  and the natural round-4 auto-scroll end attempted without success (S16/S17). 63 Static code regions promoted to
  Observed where every instruction start was fetched (analysis/tools/r2_promote_observed.py); those fetched only in
  artificial boss scenarios say so in their evidence.
Toolkit: no new issues; TK-001..TK-004 unchanged (analysis/toolkit-issues.md).

## Round 2 commentary (2026-11-30)

Status: complete for current-source readability on pass-002 (editorial audit reserved for final acceptance).
- Map changed since the round-1 baseline: entire round-1 commentary preserved at analysis/round-1/commentary/;
  fresh baseline prepared (1349 scaffold entries).
- Overlay annotations carried by physical range; 1275 entries keep round-1 review credit (identical range),
  74 new/changed entries reviewed; 847 units. All former-unknown ranges and the 4 boundary corrections have
  real names/explanations; carried defects fixed (ObjCmd codes, EnemyInit_Kind00, boss stub notes).
- Verify: byte_identical=true, source sha256 f30c3b4a...b092; reading copy commentary/reading-after.asm refreshed.
- Remaining: none for readability; classification residual bank 2 $8E6E (1 B, L-R2-001). New leads L-C2-001..002.
- Handoff: analysis/handoffs/round-002-commentary.md.


## Round 2 redirect (attempt r2-a, 2026-11-30)

Input pass-002 + round-2 commentary; no map/ROM/source change. Handoff analysis/handoffs/round-002-redirect.md;
research analysis/redirect/r2-a/. Classification unchanged: 262159/262160, 1 B unknown (bank 2 $8E6E).
- L-R2-001: exhaustive reference scan negative. $8E6E is the only unreferenced second RTS of an RTS pair in the ROM.
  Code-vs-filler remains materially ambiguous, so the byte stays unknown (rejection review in the handoff).
- L-R2-003 resolved: the spawn target is MapCol+16, which corrects the round-2 off-by-16 jumps. Bosses A, F and G
  now spawn. F and G activate at MapCol >= 256.
- Progression: bosses E/F/G/A were defeated by emulating lethal-hit flags. Natural walk-off clears ran for
  rounds 4, 5 and 6, and the **ending text was reached without register forcing** (S21). Round-4 brake path
  exercised (S20).
- L-C2-002 resolved: no $xC command in any of 35 streams; SndCmd_Halt semantics corrected. L-R1-009 resolved:
  bit0 = energy-out survival cheat, set naturally by title seq1/seq2.
- Ready: L-RD2-001 (promote 72 Static code regions, 3562 B, to Observed; artificial), L-RD2-002 (commentary fixes).

## Round 3 disassembly (2026-11-30)

Status: pass complete, ROM incomplete. Input pass-002 (analysis/state.json via map.load); output checkpoint **pass-003**
(maps/pass-003.json, generated/pass-003, analysis/pass-003-verification.json: byte_identical=true, map sha256 236e9f85...9fba).
map.validate OK; maps/current.json exported (== pass-003). input/game.nes sha256 unchanged.

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Per bank: header 16/0; PRG banks 0,1,3-15 8192/0 each; PRG bank 2 8191 classified / 1 unknown ($8E6E, physical 20094);
CHR 131072/0. Kinds: Code 43991, Data 87096, Image 131072.
- L-RD2-001 verified: analysis/tools/r3_promote_observed.py; dry run matched promote-dry.txt exactly (72 ids, 3562 B).
  All 72 promoted Static->Observed. Their evidence states that artificial-state scenarios were required and that natural
  reachability is not established. 50 partially fetched regions stay Static; none was split.
- Gameplay: the round-3 end was reached (S25, artificial). The exit gate is ProgressFlags $05CB, set by boss A's
  BossState_Controller_End. Writing it plus a column jump to 228 gives walk-off, RoundClearTask, and the round 4 intro.
  The new tag r3_round3clear promoted 2 more regions (25 B, artificial). Total provenance change: 74 regions, 3587 B.
- $8E6E (L-R2-001): no fetch in the new trace; kept unknown (accepted residual).
- Observed code regions: 612 -> 686 (23508 -> 27095 B).
Toolkit: no new issues; TK-001..TK-004 unchanged (analysis/toolkit-issues.md).

## Round 3 commentary
- Map changed vs the round-2 frozen baseline (provenance only), so the round-2 commentary was moved intact to
  analysis/round-2/commentary/ and a fresh baseline was prepared from pass-003. Names, comments and review were
  carried by physical range (1187 round-1, 59 round-2 and 103 round-3 entries; 1349/1349 reviewed).
- L-RD2-002 was applied in full: the sound command range and SndCmd_Halt exit, the ScanNewColumn contract,
  the F/G arena wait, the boss G body path, GameFlags bit0 and the $94A0 brake. The ProgressFlags exit gate
  is also documented.
- The boss life-cycle naming was corrected in all seven bosses (DrawBody/StartBattle/Battle/Defeat in place
  of wreck/sink/controller).
- verify byte_identical=true (source sha256 a41de548...92d9); reading copy refreshed.
- Handoff: analysis/handoffs/round-003-commentary.md.

## Round 3 redirect (attempt r3-a, 2026-11-30)

Input pass-003 + round-3 commentary; no map/ROM/source change. Handoff analysis/handoffs/round-003-redirect.md;
research analysis/redirect/r3-a/. Classification unchanged: 262159/262160, 1 B unknown (bank 2 $8E6E).
- Boss C/D exit answered (artificial lethal-hit emulation, natural walk-off): boss C's end leaves ProgressFlags
  $05CB=0; boss D sets it, and round 2 clears at map column 272 into round index 2 (S26, S27).
- Round 1 clear visited: boss B sets $05CB=1, round 1 clears at column 240 with the helicopter pickup (S28). All six
  round clears and the ending have now been visited. S10 (two-player) is unavailable: single-player, pad 2 is
  never read.
- New traces (r3a_* tags, 1675 new roots): no fetch at $8E6E and no Data fetch. The r2-a rejection review is
  reaffirmed. The 8 L-C2-001 entries are still unfetched.
- Ready: L-RD3-001 (38 Static code regions, 2325 B, to Observed; artificial) and L-RD3-002 (commentary).
  L-R1-004 is marked superseded.

## Round 4 disassembly (2026-11-30)

Status: pass complete, ROM incomplete. Input pass-003 (analysis/state.json via map.load); output checkpoint **pass-004**
(maps/pass-004.json, generated/pass-004, analysis/pass-004-verification.json: byte_identical=true, map sha256 5a370167...63b9).
map.validate OK; maps/current.json exported (== pass-004). input/game.nes sha256 unchanged.

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Per bank: header 16/0; PRG banks 0,1,3-15 8192/0 each; PRG bank 2 8191 classified / 1 unknown ($8E6E, physical 20094);
CHR 131072/0. Kinds: Code 43991, Data 87096, Image 131072 (no boundary/kind change).
- L-RD3-001 verified: analysis/tools/r4_promote_observed.py dry run matched analysis/redirect/r3-a/promote-dry.txt exactly
  (38 ids, 2325 B, 0 ctx mismatches); applied. Evidence states artificial-state scenarios (S14-S28); natural reachability
  not established. Observed code regions 686 -> 724 (27095 -> 29420 B). 60 partial regions stay Static.
- No new gameplay (milestones exhausted; L-R2-002 is reachability only). $8E6E kept unknown (no new evidence class).
- L-RD3-002 left ready for commentary. Handoff: analysis/handoffs/round-004-disassembly.md.
Toolkit: no new issues; TK-001..TK-004 unchanged (analysis/toolkit-issues.md).

## Round 4 commentary (2026-11-30)

Status: complete for current-source readability (audit reserved for final acceptance). Input pass-004 (provenance-only
change vs the round-3 baseline), so the round-3 commentary was moved intact to analysis/round-3/commentary/ and a fresh
baseline prepared; names/comments/review carried by physical range (1349/1349 reviewed; 5 entries revised this round).
- L-RD3-002 consumed: tested boss C/D/B exit behaviour recorded at BossC_End, BossD_End, BossB_Defeat_End,
  GameLoop_CheckExit, AtRightScreenEdge, the ProgressFlags RAM note and the bank-9 life-cycle banner (map-end columns
  240/272); boss C uncertainty resolved.
- Fresh verify byte_identical=true (source sha256 51f2e23e...22e7); reading copy refreshed.
- Classification unchanged: 262159/262160, 1 B unknown (bank 2 $8E6E). Handoff: analysis/handoffs/round-004-commentary.md.

## Round 4 redirect (attempt r4-a, 2026-11-30)

Input pass-004 + round-4 commentary; no map/ROM/source/scenario change, no emulator runs. Handoff
analysis/handoffs/round-004-redirect.md; research analysis/redirect/r4-a/. Classification unchanged: 262159/262160.
- $8E6E reasoning review: r2-a's "dead return vs filler equally consistent" premise corrected. ROM fill convention is $FF
  (all bank tails), no inter-routine island is a single byte or uniform fill, 0 NOPs in code (padcheck.out); no
  constant-high computed vector reaches $8E6E (hiconst-8e.out). Proposed L-RD4-001: 1 B Static Code (duplicate RTS,
  reachability unknown) for independent disassembly review; if rejected, terminal incomplete with the 1-byte residual.
- L-R2-002, L-C2-001, L-R1-008 deferred unchanged (reachability/quality only). All gameplay milestones visited or closed.

## Round 5 disassembly

Input pass-004 (analysis/state.json restored via map.load). Output **pass-005** (maps/pass-005.json ==
maps/current.json == maps/pass-004.json; analysis/pass-005-verification.json: ok, byte_identical, map sha256
5a370167afac5766c7530f4d66f7ce9c8d46a78bde978b36904a794bbc0d63b9). map.validate OK. input/game.nes sha256 unchanged.

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

- Per bank: header 16/0; PRG banks 0, 1, 3-15 8192/0 each; PRG bank 2 8191/1 ($8E6E, physical 20094); CHR 131072/0.
  Kinds unchanged: Code 43991, Data 87096, Image 131072.
- L-RD4-001 independent review: **REJECTED**. Narrow check analysis/round-5/rtspair-branch.out: in all four other
  RTS-RTS pairs a branch targets the second RTS; at $8E6D/$8E6E the BNE at $8E5F targets the first and nothing targets
  the second, so the "in-ROM idiom" premise fails. The other constraints only exclude competitors and give no positive
  structure; evidence-policy.md:77 applies. Byte kept Unknown. L-R2-001 blocked (terminal residual).
- No gameplay or static discovery work: no other unknown bytes; all milestones visited or closed (round-4 redirect).
- Status: **incomplete** (terminal 1-byte residual). Toolkit: no new issues (analysis/toolkit-issues.md, TK-001..004 unchanged).

## Round 5 commentary

Input pass-005 (== pass-004). maps/current.json, analysis/state.json and commentary/phase1-state.json all sha256
5a370167...63b9, identical to the frozen commentary baseline, so the existing round-4 commentary was resumed in place
(no preservation/prepare needed). Handoff analysis/handoffs/round-005-commentary.md.
- Bank 2 $8E6E source note (annotations/b02.txt -> source/game.asm) now gives the round-5 rejection rationale: the
  ROM's other RTS-RTS pairs have a branch to the second RTS, here BNE/fall-through end at the first; stays unknown.
- commentary/uncertainties.md: L-R2-001 marked blocked; "Round 5 changes" section added.
- review.json regenerated (source line refs); 1349/1349 reviewed, 855 units; the $8E6E entry is review_round 5.
- Fresh verify byte_identical=true (source sha256 688f959c...1aa2); reading copy refreshed.
- Classification unchanged: 262159/262160, 1 B unknown (bank 2 $8E6E).

## Round 6 disassembly — user-authorized manual fallback (2026-11-30)

Batch-only exception explicitly authorized by the user (at most 10 residual bytes; here 1). Input pass-005. Exact
complement re-verified on the live map first: one gap, physical 20094 length 1 (bank 2 $8E6E); no Unknown-kind regions.
- Annotated physical 20094 (1 B) as **generic Data, meaning unknown, provenance Manual** (region id 1709;
  analysis/round-6/apply_manual_fallback.py). This is a user-directed fallback, NOT an observed or statically proven
  data role; the prior code-vs-data ambiguity (r2-a, r4-a, round-5 rejection of L-RD4-001) is preserved unchanged.
  No ROM bytes modified. L-R2-001 -> closed-manual-fallback.
- Output **pass-006** (maps/pass-006.json == maps/current.json == analysis/state.json, sha256 9b15f027…29ca);
  map.validate OK; analysis/pass-006-verification.json ok, byte_identical=true.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown) — of which 262159 evidence-backed
and 1 byte (physical 20094) a user-authorized Manual generic-Data fallback, reported separately.

Handoff analysis/handoffs/round-006-disassembly.md. Next phase: round-6 commentary + final review/editorial audit.

## Round 6 commentary + final acceptance (2026-11-30)

Input pass-006 (sha256 9b15f027...29ca) differed from the frozen commentary baseline (pass-005) only at bank 2 $8E6E
(Manual Data fallback). Round-5 commentary moved intact to analysis/round-5/commentary/; fresh baseline prepared; names,
comments and review credit carried by physical range (1348 entries carried, the $8E6E entry re-reviewed in round 6).
- $8E6E note rewritten: generic data of unknown meaning, Manual user-authorized fallback, not evidence-backed; code vs
  data still unresolved. Emitted as a data byte, no label. uncertainties.md: L-R2-001 closed by fallback only.
- Final editorial acceptance: reviews reused, mechanical stale-alias/label/wording checks clean; editorial_audit recorded.
- `commentary.py audit` PASS (commentary/audit.json): byte_identical=true, 1349 regions, 1334 units; source sha256
  21e917fb...07c1; reading copy refreshed.
- Classification: 262160/262160 classified, 262159 evidence-backed + 1 byte Manual fallback.
Handoff analysis/handoffs/round-006-commentary.md.

## Coordinator final (round 6, 2026-11-30)

Final handoff analysis/handoffs/final-acceptance.md (final-terminal.md preserved as the round-5 record). Coordinator
re-verified: commentary.py verify byte_identical=true (source sha256 21e917fb...07c1), audit.json PASS, map/state sha256
9b15f027...29ca, ROM sha256 unchanged. archive-options.json updated with the manual-fallback record. Not archived.
