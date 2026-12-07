# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Coordinator log

Coordinator: goal.md sequence disassembly -> commentary -> redirect, one separate
worker per phase, sequential. Phase handoffs live in analysis/handoffs/.

| Round | Phase | Status | Input checkpoint | Output checkpoint | Verification | Leads consumed/produced | Handoff |
|---|---|---|---|---|---|---|---|
| 1 | disassembly | done 2026-12-03 (incomplete ROM) | (none; baseline created) | pass-001 | ok, byte_identical | produced L001-L009 | analysis/handoffs/round-001-disassembly.md |
| 2 | disassembly | done 2026-12-04 (incomplete ROM, 16 B unknown) | pass-001 | pass-002 | ok, byte_identical | consumed L006, L010-L019; verified L007; produced L020 | analysis/handoffs/round-002-disassembly.md |
| 3 | disassembly | done 2026-12-04 (ROM fully classified, 0 B unknown) | pass-002 | pass-003 | ok, byte_identical | consumed/verified L020 | analysis/handoffs/round-003-disassembly.md |

## Round 1 disassembly (2026-12-03)

Status: incomplete (easy gains of this pass exhausted at the practical level; see handoff).
Checkpoint: pass-001 (maps/pass-001.json, generated/pass-001, analysis/pass-001-verification.json):
verify ok=true, byte_identical=true, map_sha256 ba2bd74d06a79c749ebc0a455b803b38c6ea78a96e815c668c71452bc4551685.
Baseline: maps/baseline.json + generated/baseline verified byte-identical (raw, not classification).

ROM classification: 48.07% (126008 / 262160 bytes classified; 136152 bytes unknown).

Code 26084 bytes (Observed 18478, Static 7606); Data 99924 bytes (Static 93817, Observed 6107); 1267 regions.
Execution coverage (separate metric): 18478 bytes of code observed as fetched; 13241 unique (offset, bank-context) roots.

Per 8 KiB PRG bank (file offset 16 + bank*8192):

| 8K PRG bank | code | data | unknown |
|---|---|---|---|
| hdr | 0 | 16 | 0 |
| 0 | 0 | 8192 | 0 |
| 1 | 7 | 8185 | 0 |
| 2 | 0 | 8192 | 0 |
| 3 | 7 | 8185 | 0 |
| 4 | 0 | 8192 | 0 |
| 5 | 7 | 8185 | 0 |
| 6 | 0 | 8192 | 0 |
| 7 | 7 | 8185 | 0 |
| 8 | 0 | 8192 | 0 |
| 9 | 7 | 8185 | 0 |
| 10 | 0 | 0 | 8192 |
| 11 | 7 | 33 | 8152 |
| 12 | 0 | 785 | 7407 |
| 13 | 7 | 33 | 8152 |
| 14 | 0 | 617 | 7575 |
| 15 | 7 | 209 | 7976 |
| 16 | 2327 | 1332 | 4533 |
| 17 | 7 | 294 | 7891 |
| 18 | 0 | 768 | 7424 |
| 19 | 7 | 986 | 7199 |
| 20 | 0 | 0 | 8192 |
| 21 | 7 | 237 | 7948 |
| 22 | 0 | 128 | 8064 |
| 23 | 7 | 2529 | 5656 |
| 24 | 0 | 2022 | 6170 |
| 25 | 7 | 877 | 7308 |
| 26 | 2227 | 3667 | 2298 |
| 27 | 7 | 877 | 7308 |
| 28 | 4293 | 303 | 3596 |
| 29 | 5279 | 1269 | 1644 |
| 30 | 7131 | 408 | 653 |
| 31 | 4729 | 649 | 2814 |

Evidence summary: observed opcode fetches (analysis.contexts) over scenarios S1-S12; static closure with
verified inline-argument contracts ($C25A, $C10C, $C4E4); observed ROM data reads; tile-graphics inspection
for banks 0-9; code-referenced gap tables; vectors/reset stubs/trailers; uniform runs; menu-charset text.
Details: analysis/investigation.md. Scenarios: analysis/scenarios.json. Leads: analysis/leads.json (L001-L009).
Toolkit findings: analysis/toolkit-issues.md (2 confirmed doc/API bugs TK-001/TK-002, 1 suspected TK-005,
2 missing features TK-003/TK-004; none blocking).
Handoff: analysis/handoffs/round-001-disassembly.md

## Round 1 commentary (2026-12-03) - INTERRUPTED
- Commentary prepared from pass-001; all classified routines (418) named + documented, RAM/HW
  symbolic, inline arguments as .word, notes on all data and unknown ranges.
- Fresh verify: byte_identical true (commentary/verification.json); reading copy refreshed.
- Remaining: control-flow commentary inside large bank 8/13/14 routines (ranges in
  analysis/handoffs/round-001-commentary.md). Classification unchanged (48.07%).

## Round 1 commentary resume 2 (2026-12-03) - COMPLETE (assigned scope)
- Control-flow commentary and named branches for the ten remaining bank 8/13/14 ranges; concrete
  naming fixes (sound priority/duty swaps, NameEntry_*, battle helpers, BattleSide/BattleId).
- review.json 1616/1616 entries reviewed, 998 units, 0 pending; editorial_audit pending.
- Fresh verify byte_identical true; reading copy refreshed. Details:
  analysis/handoffs/round-001-commentary.md (Resume 2), commentary/progress.md.
- Editorial backlog: ~760 generic branch labels in earlier-reviewed routines. Classification unchanged.

## Round 1 commentary resume 3 (2026-12-03) - COMPLETE (generic label backlog)
- Generic branch labels 771 -> 41 (only single RTS/exit `_Return`/`_Done` remain); concrete
  routine renames/comment fixes (Item_Equip, ItemEffect_Revive/Heal*, Battle_SelectEnemyTarget,
  Battle_VictoryEpilogue, Member_BuildTacticList, Party_RefreshStats, stale Sub_* refs).
- review.json 1616/1616 reviewed, 998 units, 0 pending; verify byte_identical true; reading copy
  refreshed. Details: analysis/handoffs/round-001-commentary.md (Resume 3). Classification unchanged.

## Round 1 redirect (2026-12-03) - READY-FOR-DISASSEMBLY (attempt r001-a)
- Input checkpoint pass-001 (unchanged; state/map hashes verified). Classification unchanged (48.07%).
- Proposed batch (analysis/redirect/r001-a/proposals.json): code 8480 + inline words 502 + table 8 (L010),
  RAM-executed 1447 (L011), candidate code 232 (L012), text 28736 (L013), tables 15567 (L014); plus L015
  residual tables (~5.4 KiB, not packaged) and L016 generic data 1037; correction of region 451 (7 code bytes).
- Superseded L001-L005, resolved L008, updated L007. TK-005 confirmed. Handoff:
  analysis/handoffs/round-001-redirect.md

## 2026-12-04 round 1 redirect continuation r001-b - READY-FOR-DISASSEMBLY
- New batch analysis/redirect/r001-b/proposals.json (81159 B: map blocks/tables 59968, sound 12424, residual
  tables 6368, generic 1567, code/RAM 668, candidate code 164); with r001-a (54972 B) the residual is 21 bytes.
- L007 runtime shortcut works ($60-$63 patch + RETREAT -> later castle, Cao Pi boss battle). SRAM not
  writable (TK-006). Leads L006/L007/L015/L016 updated, L017-L019 added. Handoff appended.

## Round 2 disassembly (2026-12-04)

Status: incomplete (16 bytes remain ambiguous; easy gains exhausted). Input checkpoint pass-001; output checkpoint
pass-002 (maps/pass-002.json, generated/pass-002, analysis/pass-002-verification.json): ok=true, byte_identical=true,
map_sha256 6644df9be4318677a91c7ee23a6425ba4a137eb5fb85d47eefb171f189dedd1a. State analysis/state.json restored via
map.load from pass-001 and saved; maps/current.json exported and validated.

ROM classification: 99.99% (262144 / 262160 bytes classified; 16 bytes unknown).

Code 35319 bytes (Observed 18478, Static 16841); Data 226825 bytes (Static 220718, Observed 6107); 2234 regions.
Execution coverage (separate metric): unchanged Observed set from round 1; round-2 traces (artificial boss/defeat
scenario) fetched 52 instruction starts inside 13 Static code regions (all on static instruction starts) and none in Data/unknown.

Per 8 KiB PRG bank (file offset 16 + bank*8192):

| 8K PRG bank | code | data | unknown |
|---|---|---|---|
| hdr | 0 | 16 | 0 |
| 0 | 0 | 8192 | 0 |
| 1 | 7 | 8185 | 0 |
| 2 | 0 | 8192 | 0 |
| 3 | 7 | 8185 | 0 |
| 4 | 0 | 8192 | 0 |
| 5 | 7 | 8185 | 0 |
| 6 | 0 | 8192 | 0 |
| 7 | 7 | 8185 | 0 |
| 8 | 0 | 8192 | 0 |
| 9 | 7 | 8185 | 0 |
| 10 | 0 | 8192 | 0 |
| 11 | 7 | 8185 | 0 |
| 12 | 0 | 8192 | 0 |
| 13 | 7 | 8185 | 0 |
| 14 | 784 | 7407 | 1 |
| 15 | 7 | 8185 | 0 |
| 16 | 2379 | 5813 | 0 |
| 17 | 7 | 8185 | 0 |
| 18 | 0 | 8192 | 0 |
| 19 | 7 | 8185 | 0 |
| 20 | 0 | 8192 | 0 |
| 21 | 7 | 8185 | 0 |
| 22 | 0 | 8192 | 0 |
| 23 | 7 | 8185 | 0 |
| 24 | 0 | 8192 | 0 |
| 25 | 7 | 8185 | 0 |
| 26 | 3008 | 5184 | 0 |
| 27 | 4605 | 3587 | 0 |
| 28 | 6220 | 1971 | 1 |
| 29 | 5692 | 2500 | 0 |
| 30 | 7636 | 551 | 5 |
| 31 | 4904 | 3279 | 9 |

Batch review (scripts analysis/scratch-tools/r002/: validate.py, inl.py, build_entries.py, apply.py, count.py, obs.py, play.py):
- All 964 entries of analysis/redirect/r001-a + r001-b proposals (136131 B) re-validated and annotated with
  map.annotate, provenance Static (none labelled Observed), plus the region-451 split (7 B code at 0x35742).
- Checks: no overlap with map or each other; cpu+prg_banks resolve to each start; every code entry re-decoded
  (no illegal opcode, no instruction crossing the end); every jsr/jmp/branch target from new code lands on an
  instruction start (RAM blocks checked with SetHomeBank $C480/$C49E/$C4A2/$C4A6 tracking); all 270 inline
  words follow JSR to $C25A-contract users ($D10D,$FA01,$DD64,$D669,$FA2F,$C33A,$E3EE) or $C4FB (43 FarCallReturn
  words; resume W+1 is an instruction start, 41 = next byte); no code target falls inside proposed data.
- Adjustments: L012 candidate ranges split into code / inline-word / RAM-block sub-ranges (r001-a had lumped them);
  P2-ram-396BE RAM origin derived ($0601 from JSR $C4E4 at 0x396BB). RAM-executed blocks (L011/L017/L012) are Data
  with RAM-code rationale (uploaded views rejected; TK-007). Rejected entries: none.
- L012/L019 judgement: accepted as Static Code (confidence 0.7), reachability UNRESOLVED; each fills an exact gap and
  satisfies address-specific contracts (resume word = next byte, targets are established entries, internal branches).
- Residual: 5 of 21 ledger bytes classified Data (0x3632D-0x3632F, 0x3E9B0-0x3E9B1: no instruction alignment can end at
  the following established boundary). 16 bytes remain unknown (lead L020).
Gameplay: L007 recipe reproduced -> Cao Pi boss battle; ALL-OUT to defeat; defeat/revival at home castle traced
(scenario M-boss-defeat-r002). Shop/inn attempted (town house reached, interior not), tactics/level-up/ending deferred (SRAM, TK-006).
Toolkit findings: analysis/toolkit-issues.md (TK-001..TK-006 unchanged; new TK-007 RAM-upload views, TK-008 typed contexts).
Handoff: analysis/handoffs/round-002-disassembly.md

## Round 2 commentary (2026-12-04)
COMPLETE on pass-002: round-1 commentary preserved under analysis/round-1/, fresh baseline prepared and
carried by physical range; all new code/data/RAM routines named and documented (decoded message text in
comments); review.json 2240/2240 reviewed, 1621 units; verify byte-identical (game.asm 6a18e895...);
reading copy refreshed. Audit not run. Handoff: analysis/handoffs/round-002-commentary.md

## Round 2 redirect r002-a (2026-12-04)
READY-FOR-DISASSEMBLY on pass-002 (unchanged). L020 reopened: exhaustive bank-aware reference search, stale-copy proof
($FAE0), RTS-run consistency, precedent scan and 10 bounded watches (0 residual fetches) -> 6 Data proposals covering all
16 unknown bytes (analysis/redirect/r002-a/proposals.json). L012/L019 caller search negative. Ending/credits reached
artificially (M-ending-r002a). Handoff: analysis/handoffs/round-002-redirect.md

## Round 3 disassembly (2026-12-04)

Status: COMPLETE for this pass; whole-ROM classification complete (0 unknown bytes). Input checkpoint pass-002;
output checkpoint pass-003 (maps/pass-003.json, generated/pass-003, analysis/pass-003-verification.json):
verify ok=true, byte_identical=true, map_sha256 3c0aebbebe54743e273015494a7208c2ac00107740e64a5b6549c48f1de6711d.
analysis/state.json saved (map.load from pass-002 state first); maps/current.json exported and validated.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Code 35319 bytes (Observed 18478, Static 16841); Data 226841 bytes (Static 220734, Observed 6107); 2240 regions.
Accepted: lead L020, all six redirect r002-a proposals (16 B generic Data, Static): 0x1D2D3, 0x38A88, 0x3C1BE-0x3C1C2,
0x3E9AF, 0x3FAF0-0x3FAF5, 0x3FE1A-0x3FE1B. Rejected: none. Review details: analysis/investigation.md "Round 3 disassembly".
Sanity: no overlaps, no unknown ranges. Gameplay: not run (no residual to evidence; scenarios.json unchanged).
Toolkit: analysis/toolkit-issues.md (no new toolkit issues found this round; TK-001..TK-008 unchanged).

Per 8 KiB PRG bank (file offset 16 + bank*8192):

| 8K PRG bank | code | data | unknown |
|---|---|---|---|
| hdr | 0 | 16 | 0 |
| 0 | 0 | 8192 | 0 |
| 1 | 7 | 8185 | 0 |
| 2 | 0 | 8192 | 0 |
| 3 | 7 | 8185 | 0 |
| 4 | 0 | 8192 | 0 |
| 5 | 7 | 8185 | 0 |
| 6 | 0 | 8192 | 0 |
| 7 | 7 | 8185 | 0 |
| 8 | 0 | 8192 | 0 |
| 9 | 7 | 8185 | 0 |
| 10 | 0 | 8192 | 0 |
| 11 | 7 | 8185 | 0 |
| 12 | 0 | 8192 | 0 |
| 13 | 7 | 8185 | 0 |
| 14 | 784 | 7408 | 0 |
| 15 | 7 | 8185 | 0 |
| 16 | 2379 | 5813 | 0 |
| 17 | 7 | 8185 | 0 |
| 18 | 0 | 8192 | 0 |
| 19 | 7 | 8185 | 0 |
| 20 | 0 | 8192 | 0 |
| 21 | 7 | 8185 | 0 |
| 22 | 0 | 8192 | 0 |
| 23 | 7 | 8185 | 0 |
| 24 | 0 | 8192 | 0 |
| 25 | 7 | 8185 | 0 |
| 26 | 3008 | 5184 | 0 |
| 27 | 4605 | 3587 | 0 |
| 28 | 6220 | 1972 | 0 |
| 29 | 5692 | 2500 | 0 |
| 30 | 7636 | 556 | 0 |
| 31 | 4904 | 3288 | 0 |

Handoff: analysis/handoffs/round-003-disassembly.md

## Round 3 commentary / final editorial acceptance (2026-12-04)
- Status COMPLETE on pass-003. Round-2 commentary is preserved in analysis/round-2/. 2234 regions
  were carried by physical range and 6 L020 filler blocks were annotated.
- Editorial acceptance: known-role names fixed (FieldDir, ReorderCount, ObjAnimTimer, ...), 151
  operands symbolised, and the character map corrected from the font glyphs ($2C q, $63 '.',
  $7A '!'; 61 messages re-decoded). Details are in commentary/editorial-audit.md.
- `commentary.py audit` passed: byte_identical, 2240/2240 entries and 1621 units reviewed.
  analysis/current-audit.json: map/store validate ok, 100.00% classified (Code 35319 / Data
  226841 / Unknown 0).
- Handoff: analysis/handoffs/round-003-commentary.md

## Round 3 redirect r003-a (2026-12-06 coordinator note)
- Found attempt directory analysis/redirect/r003-a with scratch probes (soundness, hidden code, unresolved
  targets, town walk) but no handoff or progress entry: interrupted. Coordinator resumes the same attempt
  r003-a with a separate redirect worker on input checkpoint pass-003 (map/state 3c0aebbe...6711d).

## Round 3 redirect r003-a (completed 2026-12-06)
- **Status: TERMINAL.** There are no correction proposals (0 bytes) and no ready leads. Input
  checkpoint pass-003 (map/state 3c0aebbe...6711d), unchanged afterwards.
- Classification soundness probes found no conflicts. These covered inline-argument fall-throughs,
  reset-stub jumps, far-call banks, hidden code, reads inside code, fetches and RAM blocks. The only
  uncalled Static code is L012/L019, as known.
- Leads:
  - L009 changed from ready to deferred (labels-only; CHR extents recorded).
  - L021 was added as deferred (commentary-only: $EC prints a period, plus punctuation spacing).
  - L012 and L019 have an attempt appended.
- Gameplay: two Zhuo-town interiors were entered by ordinary input (scenario M-interior-r003a).
- Handoff: analysis/handoffs/round-003-redirect.md. Notes: analysis/redirect/r003-a/notes.md.

## Coordinator review of r003-a terminal handoff (2026-12-06)
- Rejection review inspected (handoff + r003-a/notes.md, soundness.json, orphans.json). Accepted: every
  structural conflict class resolved to a documented contract; L012/L019 reachability needs SRAM event state
  (TK-006, actual missing prerequisite) and does not affect classification; L020/$E9A0 meaning has no ROM consumer.
  No corrected inference/test identified -> no disassembly cycle (map unchanged, 0 proposals).
- Before completion goal.md requires addressing known editorial issues: L021 ($EC period/end and punctuation
  spacing in decoded message comments), the CHR over-read of the bank-tail ResetStub (note), and recorded
  L009 constant CHR upload extents (comment labels). Next: round 3 commentary final-editorial resume
  (map unchanged, resume existing commentary), then fresh audit.

## Round 3 commentary resume - final editorial (2026-12-06)
- **Status: COMPLETE.** Map unchanged (pass-003, 3c0aebbe...6711d), so the existing commentary was resumed.
  Comments only.
- L021 resolved: the text decoder follows Text_BuildLine ($EA ', ', $EB '. ', $EC '.' + end). 189 of 281
  message comments changed. L009 constant CHR extents and the bank-2/9 reset-stub CHR dual use are
  documented in source. L009 stays deferred for computed sets.
- `commentary audit`: ok, byte_identical, 2240/2240 + 1621/1621 reviewed, editorial_audit true. game.asm
  6d3bf4f4...237b8a, reading-after.asm 871cc87f...feb35.
- Handoff: analysis/handoffs/round-003-commentary.md (section "Resume (final editorial, 2026-12-06)").

## Coordinator terminal handoff (2026-12-06)
- Workflow reached its documented terminal state: whole-ROM classification complete on pass-003
  (ROM classification: 100.00% — 262160 / 262160 bytes classified; 0 bytes unknown; Code 35319, Data 226841,
  2240 regions), round-3 redirect r003-a TERMINAL with an accepted rejection review (0 proposals, no ready leads),
  and the known editorial issues (L021 text decoding, ResetStub CHR dual use, L009 extents) fixed in a final
  commentary resume.
- Verification: maps/current.json = analysis/state.json = pass-003 sha256 3c0aebbe...6711d; pass-003 verify
  byte_identical; commentary/audit.json ok, byte_identical, 2240/2240 regions, 1621/1621 units, editorial_audit
  true; archive.py editorial_status complete (read-only check). Source sha256 6d3bf4f4...237b8a, reading copy
  871cc87f...1feb35.
- archive-options.json written: 9 phase handoffs, r003-a/notes.md and round-1/2 commentary progress/uncertainties
  selected; round-1/2 copies of AGENTS/prompt/workflow template files (identical to commentary/) omitted. All
  analysis/ and commentary/ Markdown accounted for. No archive or cleanup run (not authorized).
- Open (non-classification) items: L012/L019 reachability (needs SRAM writes, TK-006), L020/$E9A0 meaning,
  L009 computed CHR sets, map-id/NPC-flag semantics. Toolkit issues TK-001..TK-008 in analysis/toolkit-issues.md.
