# Round 2 disassembly handoff

## Scope
One pass from maps/pass-001.json state (analysis/state.json): independent verification and
annotation of ready redirect leads L-003, L-004, L-006, L-008, L-009; local analyzer fix (L-008).
No gameplay run (deferred, see below).

## Checkpoint / verification
- maps/pass-002.json -> generated/pass-002; analysis/pass-002-verification.json: ok=true,
  byte_identical=true, map sha256 312151d535a506488f4dccade705c345c258fac60058e548ac6c372cbaf793a1.
- analysis/state.json saved; maps/current.json exported (565 regions, map.validate ok, identical
  to pass-002.json). input/game.nes unchanged (sha256 1a1979b9...).

ROM classification: 99.99% (131075 / 131088 bytes classified; 13 bytes unknown).
Per bank unknown: bank 0 = 4, bank 7 = 9, all others 0 (table in analysis/progress.md).
Status: incomplete (13 bytes unknown).

## Findings
- L-003: 1344 B CHR-RAM tile sets (CourtEdgeTilesLeft $B5B1, CourtEdgeTilesRight $B851) uploaded
  to pattern table $1B00-$1D9F by StreamCourtEdge; contract re-derived; E1 reads cited (Observed).
- L-004/L-006: 159 B small tables and two bank-1 VRAM strings, each bounded by a consumer index
  domain or string terminator (details analysis/investigation.md, region evidence).
- L-008: 20 B branch fall-through code; analysis/tools-round1/sa.py fixed (adds exactly these bytes).
- L-009: 19 of 20 fragments (232 B) accepted as Static code, reachability unknown (confidence
  0.6-0.85 by strength); 7:$C261-$C262 rejected.

## Leads
- Consumed: L-003, L-004, L-006, L-008, L-009 (all verified; see analysis/leads.json attempts).
- Produced: L-011 (7:$C261-$C262, 2 B, blocked: single LDA #$80 entry before $C263; needs a reference
  or observed fetch).
- Still blocked: L-010 (11 lone $60 bytes: 0:$8FA2 $9017 $90B2 $A5C9; 7:$C140 $C476 $C689-$C68A
  $CDA3 $CEB7 $D989).

## Unresolved
13 unknown bytes = L-010 + L-011. Both need a caller/table or an observed fetch; static structure
alone is insufficient under evidence-policy.md. A terminal rejection review (evidence-policy.md)
is needed before declaring exhaustion.

## Deferred
- L-005 gameplay (in-play dunk, fouls/free throws, overtime, natural full game): no remaining
  unknown byte is tied to a known state; a possible cheap test is run_until PC in
  {$C261, lone-RTS addresses} during free-throw/overtime states (recipe in leads L-005/L-011).
- Commentary: name new regions/fragments (labels CourtEdgeTiles*, VramString21/36, etc. already in
  the map); commentary follow-ups from round-1 redirect still apply.

## Toolkit
No new toolkit issues found (TK-001..TK-004 unchanged, analysis/toolkit-issues.md).
