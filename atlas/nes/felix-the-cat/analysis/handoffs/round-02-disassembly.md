# Round 2 — disassembly handoff

Game: Felix the Cat (U), NES, MMC3. Input: checkpoint pass-001 + redirect r01-a combined
ready batch L010–L021 (analysis/handoffs/round-01-redirect.md, incl. Continuation).

## Scope
One disassembly pass: restored analysis/state.json; reproduced and verified the redirect
proposals; annotated L010–L021; resolved the 2 Observed-data/code conflicts; decided all
69 residual bytes; one bounded boss-shortcut retry (S005). Server stopped at the end.

## Checkpoint
- pass-002: maps/pass-002.json (= maps/current.json), generated/pass-002,
  analysis/pass-002-verification.json — ok true, **byte_identical true**,
  map_sha256 c54cd83ec2ceeed7df0fd769e3a44f8a30b9b12b36b0a50bd36057ce6ea1671e.
- Internal store analysis/state.json (1397 regions).

## Classification
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
Per-bank table: analysis/progress.md (Round 2). Code Observed 19219, Code Static 12089,
Data Observed 34201, Data Static 65563, Text 16, CHR Image 131072.

## Verification
- traces/round-02/tools/reproduce.py re-ran proposals.py / proposals_cont.py logic with
  outputs redirected to traces/round-02/: both proposal files reproduced identically
  (redirect records untouched).
- Consumers re-checked in ROM: absolute-indexed readers of the table bases in classified
  code ($802D, $80F7, $8645, $92C7, $8C8C, $88CE, $8E83, $83A1, $8A3E/$8A49/$8A58, $931E,
  $9FDB/$9FE2, $DF86/$DF9B, $8365, $87D1, $8CE1/$8CF4).
- All 35 lead code regions: toolkit decode ends exactly at the region end on RTS/JMP, no
  unofficial opcodes; map.annotate accepted with explicit prg_banks
  ([0,1,14,15] bank 0, [12,13,14,15] banks 12/13, [-,-,14,15] fixed).
- map.validate ok; checkpoint generate+verify byte identical.

## Lead outcomes
- Verified: L010 (40538), L011 (638), L012 (1272 code + 166 data; former Observed data
  $9014-$9015/$9801-$9802 removed and reclassified as code), L013 (8060), L014 (1739 code
  + 114 data), L015 (229 data + $977A-$9848 207 code accepted on sibling-handler argument,
  unreferenced), L016 (514), L017 (209), L018 (9441), L019 (2432), L020 (754), L021 (252).
- L004 verified: residues decided (see below). L008 superseded (static only). L002
  attempted again — not reached. L009 deferred (readability).
- Residual 69 bytes: code 58 ($8568 JMP block; $9652/$97F8 SFX triples; lone RTS $9334,
  $A4FD, $A530, $A5E3, $C9C0, $E849, $FEF5 at confidence 0.6; $A66B routine head; $C9D6
  pair-6 stub; $CE01, $FA61 alternate entries); data 11 (SndDutyTable $885B; $8D03,
  $8D1F-$8D20 table bytes; $80 lead-ins bank 4 $8231 / bank 6 $8000 / bank 13 $A8EC;
  bank 1 $BFA7).

## Gameplay
- S005 bosses: traces/round-02/tools/boss2.py (lives/time refills each chunk, checkpoint
  page $0C). 1-3 (sky stage): repeated deaths, no progress; boss objects $26/$27 never
  spawned. Status attempted. Ending (S006) visited previously.

## Unresolved
- Natural reachability of all Static code (12089 bytes), esp. $977A, boss handlers,
  unreferenced residual entries.
- Low-confidence structural decisions: lone RTS bytes, $80 lead-in bytes (no consumer).
- L015 $80E9 reader not re-found by simple search (kept on redirect evidence).
- Semantics: L009 fields, $B568-$B77F format, header bytes $1E-$1F.

## Deferred
- Boss runtime visit needs Felix position RAM or a spawn contract (redirect).
- Full current-source commentary/editorial review of the new ~3.3 KiB code and ~63 KiB
  data is required before any completion claim.

## Status
**Incomplete** (classification has 0 unknown bytes; commentary/editorial completion gates
not yet met for the new regions). Toolkit: no new issues; TK-001..TK-003 unchanged,
none blocking (analysis/toolkit-issues.md).
