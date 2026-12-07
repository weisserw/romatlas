# Round 3 redirect handoff (attempt r3-a1) - NO READY LEADS; TERMINAL INCOMPLETE (1 byte)

- Input checkpoint: pass-004 (maps/pass-004.json == maps/current.json == pass-003 map, sha256
  b9306eca...9731; 262159/262160 classified). Commentary gate complete (round3-commentary.md).
- Research only. input/game.nes, maps/current.json, analysis/state.json unchanged
  (analysis/redirect/r3-a1/protected.sha256); toolkit untouched; no emulator runs needed.
- Attempt dir: analysis/redirect/r3-a1/ (longcode.py/.json, longcode_control.py,
  leads.before.json, progress.before.md, protected.sha256).

## Exact unknown complement (unchanged)
| File | CPU / bank | Byte | Neighbours | Disposition |
|---|---|---|---|---|
| 0x1C7E0 (1 B) | $C7D0, fixed bank 7, prg_banks [-,-,14,15] | $60 | Code Observed rts $C7CF (RestoreScratch) / Code Observed $C7D1 (Far_UpdatePlayer) | terminal unknown (L2-001 rejected round 3; no new discriminating constraint) |

## (a) $C7D0 - new angles tried (none reopens L2-001)
1. Far-stub layout convention (new method). The 34 Far_* stubs are not one table: they form
   groups. Four other groups begin directly after a routine's `rts` with no extra byte
   (Far_FadePalette, Far_ReadPlayerZoneInLevelBank, Far_SelectUsableWeapon,
   Far_ResetEnemyPosition); the rest follow `jmp PopBankAndReturn`. Stubs have no alignment
   ($C7D1 odd, 14/10-byte strides). Result: $C7D0 is the only gap before any stub group, but this
   is equally anomalous under "second rts" and "stray byte" - it does not discriminate. No
   far-call/dispatch table holds $C7D1 or $C7D0 (r2-a1 rtspairs.py word scan, re-confirmed by the
   round-3 disassembly operand scan).
2. Indirect-base pointer scan (corrected scope of the prior exact-word check). Prior scans looked
   only for words $C7CF/$C7D0; a (zp),y base in $C6D1-$C7D0 could also reach it. All PRG Data has
   39 such byte pairs: 2 in Bank0Data, 17 in Bank1Data, 20 in generic gap data, all at arbitrary
   offsets inside non-pointer data, none in a consumer-identified pointer table, and no Code loads
   #$C6/#$C7 immediates (r2-a1). No credible pointer; not a lead.
3. Assembler/linker patterns: no other <=4-byte non-code island exists in PRG (r2-a1), no other
   unreferenced rts;rts (r2-a1 census), no fill; so no ROM-internal convention exists that either
   interpretation could be calibrated against. Cross-release comparison is disallowed (no downloads).
4. Runtime: unreferenced byte; every prior scenario (r1-a1 10 later-game runs, r2-a1 floor 30)
   shows no fetch. Another run cannot produce a reference; not repeated.

## (b) Soundness of round-1 heuristic gap data (65 regions, 42537 B, banks 2-7)
Prior audit (L1-004): 0 control-flow targets into Data, no RTS-trick pushes (r1-a1 xrefcheck.py),
short (<16 B) jmp/jsr-terminated run scan (shortcode.py, found the 17 B now accepted as code),
7818 covered offsets across 10 artificial later-game scenarios with 0 fetches in Data.
New complementary check (r3-a1/longcode.py): every start offset in every gap region, linear
decode up to 96 B ending rts/rti/jmp, >=12 B and >=5 instrs, all official, no brk, no abs
operand <$0100 or in unmapped space, branch/jmp targets on instruction starts, and >=60% of RAM
operands shared with classified Code. Result: 0 candidates. Positive control (same filter over
bank 2-6 Code regions, longcode_control.py): 918 hits, so the filter is sensitive. Residual
risk: only code fragments that are both unreferenced and atypical (e.g. use unusual RAM or
straddle data); no concrete instance - not worth a lead.

## Compact rejection review (evidence-policy.md)
- Candidate claim: 0x1C7E0 (1 B), fixed bank 7 [null,null,14,15], Code Static "unreachable rts"
  or generic Data.
- Decisive primary artifacts: round3-disassembly.md + leads.json L2-001 round-3 attempt
  (independent rejection); r2-a1/rtspairs.py+rtspairs.json (census, word/immediate exclusions);
  commentary/source/game.asm $C7CF-$C7D1 note; r3-a1 Far-stub boundary listing (above, item 1).
- What the rejection rules out: a code claim resting on decoding plus symmetric exclusions; it
  does not establish data either (no data-role evidence). No test contradicted either role.
- Avenues considered: references (words, BE words, immediates, indexed/indirect bases, pushes),
  layout/alignment, stub-group conventions, census precedents, runtime fetch/read, fill runs.
- Scope of counterexamples: precedents (rts;rts null handlers, dead jmp slivers) rely on
  references/16-bit operand consistency absent here; stub-group boundaries elsewhere have no gap.
- Why exhausted: a single orphan byte has no internal structure to support data and admits no
  reference/fetch to support code; every remaining static and runtime method is symmetric
  between the two interpretations. Retain unknown (1 byte); proceed to final editorial audit.

## Deferred avenues (unchanged reasons, see round2-redirect.md)
L1-009 format refinement (no classification gain), unused-routine purposes (semantic only),
story-flag meanings (need natural progression), unpatched playthrough (all milestones visited).
Toolkit: no new issues.

## Recommendation
Terminal incomplete at 1 unknown byte ($C7D0). No ready leads; no further disassembly/commentary
cycle warranted. Proceed to final editorial audit/verification if desired.
