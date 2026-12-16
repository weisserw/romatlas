# Round 2 redirect handoff (attempt r2-a)

Status: COMPLETE for this redirect. Ready proposals (small) for one disassembly + commentary cycle.
Input checkpoint: pass-002 (maps/current.json == maps/pass-002.json, unchanged). Classification
100.00% (262160/262160; Code 34252 = Observed 25288 / Static 8964, Data 95506, Padding 1330,
CHR 131072); unknown complement empty. No map/state/source/ROM/toolkit edits.
Record: analysis/redirect/r2-a/notes.md (Q1-Q6); tools analysis/redirect/r2-a/tools/;
evidence analysis/redirect/r2-a/evidence/. r1-a reused, not repeated.

## Questions investigated -> findings
1. Static code that is really data / Data that is really code (Q1, new method: whole-ROM
   bank-aware control-edge graph + transitive closure, graph.py/closure.py):
   0 jsr/jmp/branch edges into Data/Padding or mid-instruction (control-edge-conflicts.txt empty);
   0 `20/4C` byte sequences targeting any known routine entry inside any Data region;
   8199 of 8964 Static bytes lie on a static control path from Observed code; 765 B in 24
   islands have no reference (static-islands.txt) - each inspected: unused bank 15 helper library
   (button-wait variants, signed divide, 16-bit helpers), alt entries and dead tails after jmp.
   No classification change justified. -> R2-4 (evidence/commentary only).
2. Shared $F2 behaviour run (Q2): full static writer domain of TeamA+3 never yields ids $8D-$EF;
   run = one-byte placeholders for ids $97-$EF plus stumble id $F0. -> R2-3.
3. Screen-address tables $F745/$F765 (Q3): only nearby reader group (SetBgChrFromTableA/B on
   BgChrPairTable) is itself unreferenced island code; generic data stands. No lead.
4. Upgrade purchase branch (Q4, deferred in r1-a; reopened with a changed method: run_until stop
   at $D84B + contract-derived input left,A instead of random input): executed (artificial e9).
   Cost 300 (= $30,000 shown), funds shown x100, QbCondition -> 5, condition <3 = "SMOKING".
   125 B Static observed, 0 conflicts. -> R2-1, R2-2.
5. Later-game/ending (Q5): MainLoop_GameOver is mode-independent; no championship/1P ending exists.
6. Banks 0-5 screens (Q6, deferred in r1-a as readability-only; reopened because the
   UploadNametable1K contract ($0400 copy, all pointers $400-aligned) fixes a page grid and
   screens.py resolves per-page consumers). -> R2-5.

## Ready leads (analysis/leads.json, recipes there)
- R2-1 medium: Static->Observed provenance, 5 regions/125 B (e9.ctx.json.gz), artificial tag.
- R2-2 medium: commentary - purchase semantics (OfferRobotUpgrade, Funds*, QbCondition, SelectOfTwo1P).
- R2-3 low: commentary - BehaviorScripts $F2 run explanation (phys 92323..92412).
- R2-4 low: evidence text for 24 islands + commentary no-caller list/helper-library note.
- R2-5 low: split banks 0-5 screen data into 1 KiB pages with consumer labels (readability).

## Deferred / rejected avenues (reasons)
- Natural reachability of the 765 B islands: negative evidence - no jsr/jmp/branch, word,
  word-1 or immediate-pair reference anywhere in ROM (r1-a S6 + Q1); nothing left to trace.
- Consumers of ScreenBaseAddrs/ScreenAttrAddrs, bank 5 $A749-$A7FF, bank 11 $BCED zero fill:
  no abs/indexed/immediate reference exists (Q3, datarefs.py); already generic data, so a
  consumer would only add semantics.
- More random/patched gameplay to observe remaining Static code: 8199 B are already statically
  connected; observing them changes provenance only, at ~1 traced frame/s (TK-002).
- Banks 6-9 PCM read verification: blocked by trace speed (TK-002); classification unaffected.
- ExplosionFrameTables vs ...2 ($06D9) semantics: already explained by code (loose vs carried).

## Another cycle?
Yes, a short one: R2-1 changes map provenance (disassembly), R2-2..R2-4 resolve open commentary
questions, R2-5 gives the remaining large undifferentiated data (banks 0-4) structure and labels.
None changes code/data classification; after this cycle the evidence-supported avenues identified
here are exhausted. Not terminal, so the full rejection review is not required; compact review of
the strongest rejection: claim "some Static island is data" - decisive evidence: idiomatic
decoding calling Observed routines, rts/jmp ends, no data read or control edge into them (Q1);
rules out data roles consistent with any consumer; competing interpretation (unreferenced data
that happens to decode) is not supported by any reader. Claim "screen tables have a consumer" -
ruled out for direct/immediate references only; an unknown computed reference is untested but
cannot change the (already generic) classification.

## Housekeeping
Gameplay: analysis/scenarios.json +2 entries (purchase visited, ending unavailable).
Toolkit: no new issues (TK-001..TK-003 unchanged, analysis/toolkit-issues.md).
Scratch /root/r2a_scratch removed; daemon/server stopped. Disk ~2.0 GB free.
