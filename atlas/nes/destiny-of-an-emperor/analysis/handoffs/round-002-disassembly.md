# Round 2 disassembly handoff

**Status: COMPLETE for this pass (ROM incomplete: 16 ambiguous bytes).** Not interrupted.

- Scope: independent review + application of the round-1 redirect batch (r001-a + r001-b proposals), residual review,
  broad gameplay via the L007 warp recipe. Commentary/ untouched (commentary must re-baseline from pass-002).
- Input checkpoint: pass-001. Output checkpoint: **pass-002** (maps/pass-002.json, generated/pass-002,
  analysis/pass-002-verification.json): ok=true, byte_identical=true, map_sha256 6644df9b...dd1a.
  analysis/state.json saved, maps/current.json exported + validated. ROM sha256 unchanged.
- ROM classification: 99.99% (262144 / 262160 bytes classified; 16 bytes unknown).
  Code 35319 (Observed 18478, Static 16841); Data 226825 (Static 220718, Observed 6107). Per-bank table: analysis/progress.md.

## Accepted (all Static provenance; none labelled Observed)
| Lead | Bytes | Notes |
|---|---|---|
| L010 | 8480 code + 510 data (inline words, $C10C table) + 7 code (region 451 split -> 500 B data + 0x35742 code) | re-decoded, targets aligned |
| L011 | 1447 Data (RAM-executed blocks) | uploaded views rejected -> Data with RAM-code rationale (TK-007) |
| L012 | 203 code + 29 data | candidate, no caller: accepted conf 0.7, reachability UNRESOLVED; split into code/inline/RAM sub-ranges |
| L013/L014/L015/L016 | 28736 / 15567 / 6368 / 1567 Data | text, tables, consumer tables, generic |
| L017 | 331 code + 337 data | window callbacks, RAM blocks (P2-ram-396BE origin derived $0601) |
| L018 | 59968 Data | map blocks/world/warp/tilesets (block index ranges re-checked) |
| L006 | 52 code + 12372 data | sound data, $854E jump tables, targets |
| L019 | 162 code + 2 inline | candidate, no caller: conf 0.7, reachability UNRESOLVED |
| residual | 5 Data | 0x3632D-F, 0x3E9B0-1: no instruction alignment ends at the following established boundary |
Rejected: none (validator: analysis/scratch-tools/r002/validate.py, inl.py; entries.json/applied_ids.json map proposal -> region id).

## Unknown residual (16 B, lead L020, blocked)
0x1D2D3 (60), 0x38A88 (EA), 0x3C1BE-C2 (EA x5 before $C1B3), 0x3E9AF (40), 0x3FAF0-F5 (stale duplicate tail
C1 A0 03 4C 1A C5), 0x3FE1A-B (60 60). Code vs padding materially ambiguous; needs a reference/fetch.

## Gameplay (analysis/scenarios.json)
- M-warp-late-boss reproduced; M-boss-defeat-r002 visited: Cao Pi battle ALL-OUT -> defeat -> home-castle revival
  (snapshots analysis/snapshots/r002_boss_caopi_start.json, r002_after_defeat_home.json). Traced: 52 fetches on new
  Static code (13 regions), consistent; 0 on data/unknown. Artificial (RAM edit), not natural reachability.
- M-shop-inn attempted (snapshot r002_town_east_house.json; interior not reached). Tactics/level-up/ending deferred:
  SRAM state required (TK-006).

## Unresolved questions
- Callers of L012/L019 fragments (indirect vectors only) - would upgrade reachability, not classification.
- L020 16 bytes. Shop/inn interior route (door coordinates or interior warp record). Ending needs SRAM writes.
- Commentary must name/document ~10 KiB new code and the RAM blocks (emitted as bytes).

## Leads
Consumed/verified: L006, L010-L019; verified L007; produced L020 (blocked); L009 unchanged (labels only).
Toolkit: analysis/toolkit-issues.md - new TK-007 (no RAM-upload views), TK-008 (string-typed contexts); TK-001..006 unchanged.
