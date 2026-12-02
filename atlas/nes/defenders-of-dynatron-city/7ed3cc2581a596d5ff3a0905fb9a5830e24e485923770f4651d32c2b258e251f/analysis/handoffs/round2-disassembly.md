# Round 2 disassembly handoff

## Scope
One disassembly pass from checkpoint pass-001 (94.91%, 13354 unknown), consuming ready leads L-008..L-016 from
analysis/handoffs/round1-redirect.md. Restored analysis/state.json (existing classifications preserved; two Data regions
corrected per L-009/L-015, one generic data block split around the L-016 table). Baseline untouched. Toolkit not modified.

## Checkpoint and verification
- Checkpoint `pass-002`: maps/pass-002.json (= maps/current.json, analysis/state.json), generated/pass-002.
- analysis/pass-002-verification.json: ok=true, byte_identical=true, rom sha256 7ed3cc25...251f, map sha256 fa857cc2...fb66.
- map.validate ok; 0 observed instruction starts (all traces + redirect + round-2 coverage) inside Data/Unknown.

## Classification
ROM classification: 99.37% (260508 / 262160 bytes classified; 1652 bytes unknown).
- Image 131072; Data 97732; Code 31704 (Observed 13428 / Static 18276). Incomplete (1652 unknown bytes remain).
- Per-bank table: analysis/investigation.md "Round 2". Residual runs: analysis/round2/unknown-runs-pass002.txt (126 runs).

## Lead outcomes (analysis/leads.json)
- L-008 verified: executed mode-handler/story/ending/map code added (Observed) and extended statically.
- L-009 verified: bank 8/9 seam routine is one Code region with an instruction split across physical banks; generator and
  verify handle it byte-identically -> no toolkit issue. Non-code test bank-end bug fixed (noncode2.py).
- L-010, L-012 verified (Observed). L-011 verified (+ScriptCmd 98-entry extent proof recorded in table evidence).
- L-013 verified (incl. $C4E3-$C5BF 221 B reached statically). L-014 verified (bank 5 table interiors).
- L-015 verified (bank 1 code + two tables with index-domain extents; anomaly: branches into the $BF1C table).
- L-016 verified (two bank-11 routines + 168-byte sprite record table).
- L-002 superseded; L-003 and L-007 verified-partial; new L-017 (unreferenced code-like routines), L-018 (residue).

## Methods worth reviewing (analysis/investigation.md items 2, 5-7)
- Walker contracts: switchable bank-pair contract (observed without exception), BIT-skip idiom, balanced-stack callee rule.
- Generic data: island2.py (n-gram continuity / pattern, calibrated on code windows), dref2.py (consumer-read tables),
  pure-data-bank and data-zone island review (no code/fetch/entry in bank or zone). These are Static, confidence 0.7-0.85;
  reviewers may challenge individual blocks (lists: analysis/round2/island2-blocks.json, region evidence strings).

## Gameplay
S18-S24 (analysis/scenarios.json; script analysis/round2/batch3.py; evidence analysis/round2/evidence/): pages $82/$87, later
sewer levels $25/$3D, last interior $45 (garbled by direct patch), roster level 7, blimp attempt. All executed 0 new unknown
bytes. Bosses / blimp destruction / natural chapter completion still not reached.

## Unresolved / deferred
- L-017: unreferenced code-like routines (bank 9 $AC49-$AC7E and $AF13, bank 15 $E204-$E211, bank 5 $BFCA-$BFFF, bank 14
  $D1E4, bank 1 $BF8B). Missing fact: an entry (indirect dispatch or RAM vector) - needs redirect tracing of the states that
  use them; byte search found no direct/RTS-trick reference.
- Mixed gap bank 12 $8D2B-$8D47 (table head + code-like tail), bank 3 $A146-$A177 (embedded code target), banks 0/4 small
  islands blocked by conservative fixed-bank call targets.
- Remaining walker stops: 3 ret-unverified, 4 unresolved (pass2.py output).
- Blimp fight: hold [left] to camera 0 (S14) then attack; boss levels unknown.

## Why the pass ended
Ready leads consumed; seven new gameplay scenarios yielded no new executed bytes; static/consumer/island tests reached a fixed
point (rerun finds 0 qualifying gaps). Remaining residue needs per-gap redirect review or entry discovery.

## Toolkit
No new toolkit issues found this pass (TK-001..TK-003 unchanged): analysis/toolkit-issues.md.
