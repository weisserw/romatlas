# Round 2 disassembly handoff (pass-002)

Status: DONE (one disassembly pass). All bytes classified; overall project completion still needs
commentary of the 664 new regions and coordinator acceptance (not claimed here).

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

## Scope
- Input: checkpoint pass-001 (analysis/state.json restored via map.load), r1-a redirect handoff and ledger
  analysis/redirect/r1-a/unknown-ledger.json (660 ranges / 7,358 bytes; matched analysis.unknown exactly).
- Ready leads verified under evidence-policy.md: L-011, L-012, L-014, L-015, L-016, L-017, L-018, L-019, L-020.
- No gameplay runs (no byte gain left). L-003 deferred.
- Evidence/scripts: analysis/pass-002/ (common.py, verify.py -> ledger-check.json, contract.txt, l014.txt,
  codecheck.py -> l015-016.txt, l017-l011-l012-l018.txt, l020.txt, build_annotations.py -> annotations.json,
  apply.py, observed-upgrades.json, counts.txt). Own daemon socket /tmp/romatlas-b8ac-p2.sock.

## Checkpoint and verification
- maps/pass-002.json (sha256 241c639df5aca45b220a992df6f25f595618e35e9257a11ebdba498929fe56cd) = maps/current.json;
  generated/pass-002; analysis/pass-002-verification.json: ok=true, byte_identical=true; map.validate ok;
  analysis/state.json saved. No region overlaps.

## Verification summary (what was checked per lead)
- All ranges: no direct JSR/JMP/branch target from classified code (fixed-bank $A000 calls resolved through
  the preceding SetPrgBankA000 immediate), no observed fetch (31,949 contexts), neighbours checked.
- L-019 bank-level control contract recomputed (contract.txt): Code only in banks 1,2,3,5,7,9,11,13,30,31;
  44 fixed-bank calls into $A000 select odd banks 1-13; sole cross-window transfer into $8000-$9FFF is
  bank 3 JSR $967F; indirect vectors from fixed-bank immediates/tables; pushed pairs < $8000.
  All 597 pockets flanked by Data (3 bank-end bytes adjoin next-bank code). Bank-2 pockets disjoint from $967F island.
- L-014: copies differ from live code only by consistent +4 operand shifts; $EC27/$E807 are mid-instruction;
  copies start mid-instruction -> non-executable data (stale image), plus F0/BE fill.
- L-015/L-016: complete official decodes, end RTS/JMP to classified instruction starts, no incoming references.
  Classified Code Static (0.75-0.8) on structure only; reachability unproven, no caller known.
- L-011/L-012/L-018: consumer index domains bound each table; following code starts are referenced entries.
  Extra consumer-bounded range found in the ledger: bank5 $B367-$B36B (LDX $B364/$B365,Y, Y<=6).
- L-020: content continues flanking data; code that follows starts at referenced entries ($BCFD, $AD68, $DEF2).

## Leads
- Consumed (verified): L-011, L-012, L-014, L-015, L-016, L-017, L-018, L-019, L-020.
- Updated: L-004/L-010 (39 Static code regions, 922 bytes, upgraded to Observed from r1-a fetches in
  artificial RAM-patched runs; 37 partially observed regions left Static), L-003 (deferred, unchanged recipe).
- Produced: none. Still open for commentary/redirect: L-003 (observation only), L-008, L-009 (semantic labels),
  L-013 (CPU views for data labels / TK-004).

## Remaining unknown ranges
None. Residual uncertainty (not unknown bytes): reachability of 25,485 Static code bytes incl. the 174 new
bytes; semantic roles of generic data pockets; the L-014 regions are leftover code images classified as data
because they cannot execute correctly in this build.

## Per-bank counts (bytes)
| Bank | Code (Static) | Code (Observed) | Data | Unknown |
| --- | --- | --- | --- | --- |
| Header | 0 | 0 | 16 | 0 |
| PRG 0 | 0 | 0 | 8192 | 0 |
| PRG 1 | 6978 | 905 | 309 | 0 |
| PRG 2 | 152 | 0 | 8040 | 0 |
| PRG 3 | 3215 | 3938 | 1039 | 0 |
| PRG 4 | 0 | 0 | 8192 | 0 |
| PRG 5 | 1460 | 3112 | 3620 | 0 |
| PRG 6 | 0 | 0 | 8192 | 0 |
| PRG 7 | 1120 | 3113 | 3959 | 0 |
| PRG 8 | 0 | 0 | 8192 | 0 |
| PRG 9 | 4497 | 618 | 3077 | 0 |
| PRG 10 | 0 | 0 | 8192 | 0 |
| PRG 11 | 337 | 0 | 7855 | 0 |
| PRG 12 | 0 | 0 | 8192 | 0 |
| PRG 13 | 1260 | 0 | 6932 | 0 |
| PRG 14 | 0 | 0 | 8192 | 0 |
| PRG 15 | 0 | 0 | 8192 | 0 |
| PRG 16 | 0 | 0 | 8192 | 0 |
| PRG 17 | 0 | 0 | 8192 | 0 |
| PRG 18 | 0 | 0 | 8192 | 0 |
| PRG 19 | 0 | 0 | 8192 | 0 |
| PRG 20 | 0 | 0 | 8192 | 0 |
| PRG 21 | 0 | 0 | 8192 | 0 |
| PRG 22 | 0 | 0 | 8192 | 0 |
| PRG 23 | 0 | 0 | 8192 | 0 |
| PRG 24 | 0 | 0 | 8192 | 0 |
| PRG 25 | 0 | 0 | 8192 | 0 |
| PRG 26 | 0 | 0 | 8192 | 0 |
| PRG 27 | 0 | 0 | 8192 | 0 |
| PRG 28 | 0 | 0 | 8192 | 0 |
| PRG 29 | 0 | 0 | 8192 | 0 |
| PRG 30 | 2274 | 3806 | 2112 | 0 |
| PRG 31 | 4192 | 3173 | 827 | 0 |
| CHR | 0 | 0 | 262144 | 0 |

Totals: Code 44,150 (Observed 18,665, Static 25,485); Data 480,154; Unknown 0. Execution coverage is a separate
metric (Observed code bytes above).

## Notes for commentary
- 664 new regions have no labels; suggested names: FillNametablePage ($EBE3), UploadAttributePage ($EC04),
  DivideBy10 ($D9CD), sound stubs $CE41/$CE48/$CE4F/$CEE9/$CFA5/$CFAC/$CFB3/$CFBA. Evidence strings carry the
  consumer for each table tail.

## Toolkit findings
No new toolkit issues found in this pass. TK-001..TK-005 unchanged (analysis/toolkit-issues.md).
