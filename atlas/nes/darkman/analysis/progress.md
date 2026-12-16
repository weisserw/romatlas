# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Coordinator log

Coordinator: goal.md (disassembly -> commentary -> redirect, sequential separate workers).

| Round | Phase | Status | Input checkpoint | Output checkpoint | Handoff | Notes |
|---|---|---|---|---|---|---|
| 1 | disassembly | done (easy-gain exhaustion) | (none; fresh workspace) | pass-001 (byte-identical ok) | analysis/handoffs/round-01-disassembly.md | 97.33% (255165/262160; 6995 unknown); leads L001-L006 produced |
| 1 | commentary | done (gate met: all classified source reviewed; byte-identical verify) | pass-001 | commentary/verification-round01.json (source sha 7a532813...) | analysis/handoffs/round-01-commentary.md | reading copy commentary/reading-after.asm; 54 indexed-read unknown chunks (843 B) raised for redirect |
| 1 | redirect | done; recommendation (a) new cycle | pass-001 + round-01 commentary | analysis/redirect/r01/ (ledger.json) | analysis/handoffs/round-01-redirect.md | ready leads L007-L011 produced; L001-L003 consumed, L006 resolved |
| 2 | disassembly | done (easy-gain exhaustion) | pass-001 | pass-002 (byte-identical ok) | analysis/handoffs/round-02-disassembly.md | 100.00% displayed (262151/262160; 9 bytes unknown); L007-L009,L011 consumed, L010 partial, L012 produced |
| 2 | commentary | done (gate met; byte-identical verify) | pass-002 | commentary/verification-round02.json (source sha ec805b59...) | analysis/handoffs/round-02-commentary.md | round-1 commentary preserved in analysis/round-1/; Q1-Q4 for redirect |
| 2 | redirect | done; recommendation (a) | pass-002 + round-02 commentary | analysis/redirect/r02/ | analysis/handoffs/round-02-redirect.md | L012 consumed; ready L013 (+6 B code), L014/L015 role splits; 3 lone rts bytes rejection review (coordinator reviewed: sound, incl. addr-1 pointer search) |
| 3 | disassembly | done | pass-002 | pass-003 (byte-identical ok) | analysis/handoffs/round-03-disassembly.md | 100.00% displayed (262157/262160; 3 lone $60 bytes unknown); L013-L015 consumed |
| 3 | commentary | done (gate met; byte-identical verify) | pass-003 | commentary/verification-round03.json (source sha 4d2dbde8...) | analysis/handoffs/round-03-commentary.md | round-2 commentary preserved in analysis/round-2/; symbol clash fixed |
| 3 | redirect | done; recommendation (c) terminal incomplete | pass-003 + round-03 commentary | analysis/redirect/r03/ (avenues.json) | analysis/handoffs/round-03-redirect.md | rejection review inspected by coordinator: sound (all entry mechanisms A-D negative; no discriminating test remains); PlayerState comment correction pending |
| 3 | commentary (resume, editorial) | done; byte-identical verify | pass-003 (map unchanged) | commentary/verification-round03b.json (source sha ca72858e...) | analysis/handoffs/round-03b-commentary.md | PlayerState correction applied |
| - | coordinator terminal | justified terminal INCOMPLETE (3 unknown bytes); workflow terminated, ROM not complete | pass-003 | archive-options.json written (no archive run) | analysis/handoffs/final-coordinator.md | 100.00% displayed (262157/262160; exact 99.998856%) |

## Round 1 disassembly pass (2026-11-30 .. 2026-12-01) - checkpoint pass-001

ROM classification: 97.33% (255165 / 262160 bytes classified; 6995 bytes unknown).

Status: incomplete (6995 PRG bytes unknown). Ended at easy-gain exhaustion for this pass.
Checkpoint: maps/pass-001.json, generated/pass-001, analysis/pass-001-verification.json (ok=true, byte_identical=true,
map_sha256 0542e7bc...). Baseline: maps/baseline.json, generated/baseline (verified byte-identical).
Handoff: analysis/handoffs/round-01-disassembly.md.

| Section | Code | Data | Unknown |
|---|---|---|---|
| Header (0x0-0xF) | 0 | 16 | 0 |
| PRG 16K bank 0 (8K 0,1; 0x00010) | 3827 | 12113 | 444 |
| PRG 16K bank 1 (8K 2,3; 0x04010) | 5691 | 10370 | 323 |
| PRG 16K bank 2 (8K 4,5; 0x08010) | 3355 | 11929 | 1100 |
| PRG 16K bank 3 (8K 6,7; 0x0C010) | 2804 | 11956 | 1624 |
| PRG 16K bank 4 (8K 8,9; 0x10010) | 13667 | 2398 | 319 |
| PRG 16K bank 5 (8K 10,11; 0x14010) | 153 | 15270 | 961 |
| PRG 16K bank 6 (8K 12,13; 0x18010) | 2038 | 12406 | 1940 |
| PRG 16K bank 7 (8K 14,15; 0x1C010) | 13055 | 3045 | 284 |
| CHR ROM (16x8K) | 0 | 131072 | 0 |
| Total | 44590 | 210575 | 6995 |

Code: 44,590 bytes in 685 regions (27,917 bytes Observed provenance, rest Static via tools/walk.py bank model + jump tables).
Data: CHR ROM 131,072 (16 regions), header, vectors/stub filler, 20 jump tables, 162 generic data regions (78,973 bytes; rules in
analysis/investigation.md / tools/build_data.py). Execution coverage: 16,177 observed (offset,context) opcode records in
analysis/observed-contexts.json (all 23 stage indices visited with RAM patch $0499; scenarios in analysis/scenarios.json).
Toolkit findings: 1 confirmed bug (NES-001 input params ignored), 2 missing features (NES-002 MMC1 static discovery, NES-003 trace speed);
see analysis/toolkit-issues.md. Leads produced L001-L006 (analysis/leads.json).

## Round 1 commentary (2026-12-01) - input checkpoint pass-001

Status: complete (current-source readability). Prepared commentary/ with the toolkit
`commentary.py prepare`; source rendered by tools/cm.py from before/game.asm + annotations.
All 471 routines descriptively named (335 own block comments, rest group-covered), all 753
referenced RAM addresses symbolic, jump tables as .addr lists, data/unknown regions noted.
Verification: `commentary.py verify` ok=true byte_identical=true (commentary/verification-round01.json,
source sha256 7a532813...). Reading copy refreshed: commentary/reading-after.asm.
review.json: 1079 entries reviewed, 917 units, editorial_audit pending.
Classification unchanged (97.33%, 6995 unknown bytes). Redirect questions: 54 code-referenced
unknown chunks (843 B), bank-6 command handlers at $8430, small unreferenced pockets.
Handoff: analysis/handoffs/round-01-commentary.md. No toolkit issues found in this phase.

## Round 1 redirect r01 (2026-12-01) - input checkpoint pass-001

Status: complete; recommendation (a) another disassembly -> commentary -> redirect cycle. No map/state/source changes.
Research: analysis/redirect/r01/ (rd.py, xref.py, gapview.py, music.py, ledger.py/ledger.json, notes-bank6.md, spawn.py,
newcov-boss49..52.json, captures/). Every one of the 6995 unknown bytes has a disposition in ledger.json:
code-proposal 210 B, data-specific 1641 B (music), data-generic 5141 B, leave-unknown 3 B (lone rts bytes).
Key findings: the bank-6 dispatch tables are indexed by the raw command byte (+$80/+$F0 bases). This resolves the F5 order handler $8430,
pattern cmd $84 $85F8, and two rule-A misclassifications (code $8714-$871C, $88EA-$88FC; $8430/$88EA observed via
run_until in an artificial stage-13 run). A full music parser covers 1864 unknown bank-6 bytes. The unreferenced StopSoundEffect $8077
and its wrapper $ED96 were found, plus orphan bank-0/4 fragments. All other gaps were inspected and found to be non-code (text, screen/level maps, consumer tables).
Q4 resolved (InitSectionMap caller is bank 1 only); L006 resolved (briefing then section 12).
Gameplay: credits, CONTINUE and 2P start were visited; bosses 49-52 were spawned artificially (coverage files); mask and natural boss arenas remain unvisited.
Ready leads: L007, L008, L011 (high), L009 (medium), L010 (low). Consumed: L001-L003; L006 verified; L005 partial.
Handoff: analysis/handoffs/round-01-redirect.md. No new toolkit issues found.

## Round 2 disassembly (2026-12-01) - input pass-001 -> checkpoint pass-002

Status: incomplete (easy-gain exhaustion; 9 unknown bytes). Checkpoint pass-002: ok=true, byte_identical=true
(maps/pass-002.json sha256 a862f9f8...; analysis/pass-002-verification.json).
ROM classification: 100.00% (262151 / 262160 bytes classified; 9 bytes unknown).
(exact 99.9966%; not complete.) Code 44822, Data 217329, Unknown 9. Per bank (code/data/unknown): b0 3840/12543/1, b1 5691/10693/0,
b2 3355/13029/0, b3 2804/13580/0, b4 13763/2615/6, b5 153/16231/0, b6 2141/14242/1, b7 13075/3308/1, header 0/16/0, CHR 0/131072/0.
Leads: L007, L008, L009, L011 consumed (verified); L010 partly accepted (4 routines + 1 table), with the two `jmp $C206` stubs rejected (left unknown);
L012 produced (residual review). Corrections: rule-A Data -> Code at bank 6 $8714-$871C and $88EA-$88FC (jump-table handler entries).
Remaining unknown: 0x001EA, 0x12DCF-0x12DD1, 0x12E16-0x12E18, 0x184DC, 0x1EF1D. Evidence: analysis/disasm/r02/ (gap-check.json, apply_r02.py).
No gameplay run (residuals are not execution-decidable). No new toolkit issues found (analysis/toolkit-issues.md).
Handoff: analysis/handoffs/round-02-disassembly.md.

## Round 2 commentary (2026-12-01) - input checkpoint pass-002

Status: complete (current-source readability for all classified source). Map changed since round 1, so the round-1
commentary was preserved under analysis/round-1/ and a fresh baseline prepared (1090 regions); annotations carried by
physical address, 188 changed review entries re-reviewed, 902 carried. Verify: ok=true, byte_identical=true
(commentary/verification-round02.json, source sha256 ec805b59...). Reading copy: commentary/reading-after.asm.
Highlights: bank-6 sound driver fully named (all command handlers, split tables, per-channel arrays, SFX virtual channels;
round-1 $F3/$F4 swap fixed); all 120 generic Tbl_ names replaced; @skip labels 111 -> 2; DPCM samples found at $F680/$F880;
"derm" stage-select cheat documented. Remaining unreviewed ranges: none. Redirect questions Q1-Q4 in the handoff.
Handoff: analysis/handoffs/round-02-commentary.md. No toolkit issues found.

## Round 2 redirect (attempt r02, 2026-12-01) - input pass-002
Research only (no map/state/source change); analysis/redirect/r02/. Handoff analysis/handoffs/round-02-redirect.md.
- Residual 9 B (L012 consumed): bank-4 `jmp SoftReset` stubs re-assessed with a corrected code-vs-data inference (target identity,
  exact fit, type-9 -> type-36 copy correspondence, idiom at $F62A) -> L013 ready (+6 B code). Lone rts bytes $81DA/$84CC/$EF0D:
  rejection review recorded, keep unknown (3 B).
- Map consistency: 0 control-flow/jump-table targets in Data; 0 Code fall-through into Data; 0 rule-A data sequences reaching known
  routine entries (cf-into-data.json, fallthrough.py, ruleA-calls.json).
- L014 (bank-6 music patterns 94-100 in $A6FB-$A78C; fill to $BF5F) and L015 (bank-7 tail: padding, DPCM samples, fill) ready, 0 B gain.
- Gameplay: 'derm' password stage select confirmed with natural input (S-r02-derm-stage-select).
- Recommendation (a): disassembly with L013-L015. No toolkit issues found.

## Round 3 disassembly (2026-12-01) - input pass-002 -> checkpoint pass-003
Checkpoint pass-003: ok=true, byte_identical=true (analysis/pass-003-verification.json, map sha256 82d75c37...).
ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).
(exact 99.9989%; not complete.) Code 44828, Data 217268, Padding 61, Unknown 3. Per bank (code/data+padding/unknown): b0 3840/12543/1,
b1 5691/10693/0, b2 3355/13029/0, b3 2804/13580/0, b4 13769/2615/0, b5 153/16231/0, b6 2141/14242/1, b7 13075/3308/1, header 0/16/0, CHR 0/131072/0.
Leads consumed (verified): L013 (bank-4 `jmp SoftReset` stubs $ADBF/$AE06 -> Code Static conf 0.6, no known entry), L014 (bank-6
music patterns $A6FB-$A78C / fill $A78D-$BF5F split), L015 (bank-7 tail: Padding $F643-$F67F, DpcmSample0/1, continuation, fill).
Remaining unknown: 0x001EA, 0x184DC, 0x1EF1D (lone $60; r02 rejection review stands). No gameplay run. Evidence: analysis/disasm/r03/apply_r03.py.
No new toolkit issues found (analysis/toolkit-issues.md). Handoff: analysis/handoffs/round-03-disassembly.md.

## Round 3 commentary (2026-12-01) - input checkpoint pass-003

Status: complete (current-source readability for all classified source). Map changed since round 2, so the round-2
commentary was preserved under analysis/round-2/ (checksums analysis/round-2.sha256) and a fresh baseline prepared
(1085 regions); annotations/review carried by physical range: 1023 carried, 53 carried+revised, 9 changed entries re-reviewed.
Verify: ok=true, byte_identical=true (commentary/verification-round03.json, source sha256 4d2dbde8...). Reading copy:
commentary/reading-after.asm. Highlights: pass-003 regions commented (OrphanJmpSoftReset1/2, music patterns 94-100, bank-6 fill,
DPCM padding/samples/continuation/fill; DpcmSample0/1 one symbol set); rope physics explained and $03D6-$03DF named; hi-score
digits/names swap from rounds 1-2 corrected; fighting-enemy phase-0 branch labels; last generic @skip labels named.
Remaining unreviewed ranges: none. Handoff: analysis/handoffs/round-03-commentary.md. No toolkit issues found.

## Round 3 redirect (2026-12-01) - attempt r03, input checkpoint pass-003
Research only (no map/state/source change); analysis/redirect/r03/. Handoff analysis/handoffs/round-03-redirect.md.
- Lone $60 bytes 0x001EA/0x184DC/0x1EF1D: new avenues (immediate hi/lo pairs incl. pha/pha/rts, indirect-jmp vector writers,
  RAM code transfers, relocation-tolerant opcode-skeleton copies) all negative (avenues.json). r02 rejection review stands; keep 3 B unknown.
- Gameplay: stage 6 boss (type 49) spawned from its natural section-end record via an artificial pit-bridge walk
  (S-r03-boss49-pitbridge, visited-artificial); fight not completed (no arena floor collision in patched state).
  Finding: PlayerState $033F=1 = airborne/falling (commentary note too narrow).
- Leads: none. Recommendation (c) terminal incomplete. No toolkit issues found.

## Round 3b commentary follow-up (2026-12-01) - checkpoint pass-003 (unchanged)
Editorial correction from the round-3 redirect: PlayerState $033F=1 documented as the ordinary airborne state (kill = PlayerDying
+ airborne, collision skipped, out-of-bounds below Y $100 ends the section). Updated RAM notes (PlayerState, PlayerSpeedYLo,
PlayerDying), PlayerState01_Airborne, ProbePlayerTiles (+ branch @clearProbesWhileDying), CheckPlayerOutOfBounds, KillPlayer,
DamagePlayer; 6 review entries marked revised in round 3b. Verify ok, byte_identical (commentary/verification-round03b.json);
reading copy refreshed. Pre-edit copy: analysis/round-3/commentary/. Handoff: analysis/handoffs/round-03b-commentary.md.

## Round 4 user-authorized residual fallback (2026-12-01) - input pass-003 -> checkpoint pass-004

Context: the goal workflow ended at a justified terminal INCOMPLETE handoff (analysis/handoffs/final-coordinator.md) with 3 unknown bytes.
The user explicitly authorized a batch-only exception (applies only when at most 10 physical ROM bytes remain unclassified):
mark the remaining bytes as generic Data with UNKNOWN meaning, Manual provenance. This is a user-directed fallback, not an
observed or statically proven data role, and it does not reopen redirect research.

- Complement verified first (analysis/disasm/r04/apply_fallback.py --check against analysis/state.json == maps/pass-003.json):
  exactly 3 bytes, matching the authorized list: physical 0x001EA (offset 490, bank 0 $81DA), 0x184DC (offset 99548, bank 6 $84CC),
  0x1EF1D (offset 126749, bank 7 $EF0D); 1 byte each.
- Prior ambiguity (preserved, unchanged): each is a lone $60 directly after a terminal instruction with no branch/jump/pointer/
  RTS-trick/table/RAM-copy reference; $60 is both the rts opcode and the blank-tile/fill value, so code vs data stayed materially
  ambiguous. Rejection reviews: analysis/handoffs/round-02-redirect.md, round-03-redirect.md (analysis/redirect/r02/residual-refs.json,
  convention.json, analysis/redirect/r03/avenues.json). The fallback does not resolve this ambiguity; the bytes may be unreferenced rts.
- Applied with the supported JSON-RPC map.annotate (new region ids 1098-1100): kind Data, provenance Manual, confidence 0.1, no label,
  evidence/comment text stating "user-directed fallback, meaning unknown". ROM bytes unchanged. map.validate ok, map.save
  analysis/state.json, map.export maps/current.json; analysis.unknown total 0; CLI map validate / store validate ok.
- Checkpoint pass-004: ok=true, byte_identical=true (analysis/pass-004-verification.json, map sha256 c198ddeb...).
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Code 44828, Data 217271, Padding 61.
  Of these, 262157 bytes are evidence-backed (Observed/Static); 3 bytes are the Manual user-directed fallback above and must be
  reported separately from proven classification. Per bank (code/data+padding/unknown): b0 3840/12544/0, b1 5691/10693/0,
  b2 3355/13029/0, b3 2804/13580/0, b4 13769/2615/0, b5 153/16231/0, b6 2141/14243/0, b7 13075/3309/0, header 0/16/0, CHR 0/131072/0.
- Next: round-4 commentary (re-prepare against pass-004, preserve round-3 commentary under analysis/round-4-pre/), final review,
  strict editorial audit, fresh byte-identical verification. No toolkit issues found in this step.

## Round 4 commentary + final acceptance (2026-12-01) - checkpoint pass-004
Separate commentary worker: round-3b commentary preserved in analysis/round-3b/ (sha256 check ok); fresh prepare on pass-004
(1085 regions, byte-identical); review credit carried (1068 unchanged, 14 revised, 3 fallback entries re-reviewed); 1196 units.
Final review + strict editorial audit: commentary/editorial-audit.md (separate fallback section). Coordinator re-ran
`commentary.py audit`: ok=true, byte_identical=true, reviewed_regions=1085, reviewed_units=1196, editorial_audit=true,
source sha256 2e98bfa0.... Handoff analysis/handoffs/round-04-commentary.md. Fallback record analysis/handoffs/residual-fallback.md;
final-coordinator.md addendum. archive-options.json updated (all analysis/commentary Markdown accounted for). No archive/cleanup run.
Final status: map 0 unknown bytes = 262157 proven + 3 Manual user-directed fallback (not proven classification). No toolkit issues found.
