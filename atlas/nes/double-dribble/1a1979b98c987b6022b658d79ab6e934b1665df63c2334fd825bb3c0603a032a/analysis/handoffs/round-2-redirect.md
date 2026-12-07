# Round 2 redirect handoff (attempt r2-a1)

Status: TERMINAL INCOMPLETE. No ready leads; 13 bytes remain Unknown. Rejection review below.

## Checkpoint / scope
- Input: maps/pass-002.json (sha256 312151d5...a1 = maps/current.json) + commentary round 2.
  ROM, map, internal state, source and configured binary unchanged; runtime used a copy of the
  state store. Proposed bytes: 0. Accepted classification: 99.99% (131075/131088).
- Research: analysis/redirect/r2-a1/ (notes.md, unknown-ledger.json, xref.txt, termstats.txt,
  ramcode.txt, exp-*.json, *.png, tools/). Leads: L-005/L-010/L-011 updated in analysis/leads.json.

## Residual ledger (analysis/redirect/r2-a1/unknown-ledger.json)
L-010 (11 B, all $60): 0:$8FA2 $9017 $90B2 $A5C9; 7:$C140 $C476 $C689-$C68A $CDA3 $CEB7 $D989.
Bank 0 in the $8000 slot (context [0,1,14,15]); bank 7 fixed $C000. Nine follow an RTS/JMP between
code routines; $C689-$C68A follow the $FF terminator of VramStream_00 and precede Observed code.
L-011 (2 B): 7:$C261-$C262 = LDA #$80, after Mode6_ReturnToTitle's JMP, before SetTimerNextStep.

## Methods and results (details: r2-a1/notes.md)
- New static methods (not run in r1-a1): RTS-trick targets (T-1) in words/operands; immediate
  lo/hi pairs; split lo/hi tables from all paired indexed loads; RAM/self-modifying code search;
  terminator-adjacency statistics; fill value. Result: no reference (hits are byte noise in
  DPCM/VRAM/metasprite data or indices beyond real table extents); no PHA/PHA/RTS dispatch; no
  code runs from RAM; the only indirect JMPs are DispatchJumpTable and the bank-1 sound vector.
- All 10 classified "RTS directly after RTS/JMP" sites are reached through jump-table words or
  observed (null state handlers). The residuals are the only such bytes with no entry.
- Padding elsewhere in banks 0/2/7 is uniform $FF; $60 is not the toolchain fill.
- Runtime (artificial patches from snap_midgame; fetch coverage of all 13 offsets): in-play dunk
  cutscene, free-throw lineup, tie at game end, GameMode 6 and 7 -> no residual fetched. VramStream_00
  Read trace: decoder reads exactly 42 B and stops at $C688; $C689/$C68A never read.
- Gameplay checklist: S13 dunk/free throws visited (artificial); S11 overtime does not exist (tie ->
  title, static + runtime); S15 modes 6/7 visited (artificial, no natural writer). Only S14
  (natural full 4-period game) is deferred; ending/loss/half-time were already visited.

## Rejection review
| Item | L-010 (11 B lone $60) | L-011 (7:$C261-$C262) |
|---|---|---|
| Claim tested | Code (RTS, Static, reachability unknown) vs generic data/fill | Code (alternate entry LDA #$80 falling into SetTimerNextStep) vs data |
| Decisive evidence | r2-a1/xref.txt, termstats.txt, ramcode.txt, exp-{dunk,freethrow,tie,mode6,mode7}.json, exp-stream0-reads.json; r1-a1/notes.md item 6 | r2-a1/xref.txt, exp-mode6.json, exp-mode7.json; MainModeTable ($C199: entries 6 and 7 = $C258) |
| What it rules out | Any direct, word, T-1 (RTS-trick), immediate-pair, split-table or RAM-code entry; fetch in all visited states (S01-S15); stream-0 overrun data for $C689-$C68A; toolchain $FF fill | Same reference forms; mode 7 as an entry (it dispatches to $C258); fetch in artificial mode 6/7 runs |
| Scope of negatives | Static scans cover the whole ROM. Runtime covers only visited states; it does not prove the bytes are unused | Same |
| Constraints considered together | All 11 bytes = $60; boundary positions; non-fill value; in-ROM precedent of table-dispatched RTS null handlers | Same opcode shape as Mode3_StartFlash (LDA #imm -> SetTimerNextStep); modes 6/7 share one handler; no natural GameMode 6/7 writer |
| Strongest competing interpretation | Vestigial RTS instructions (null handlers whose table entries were removed, or doubled RTS in source): unreachable code. Alternative: `.db $60` bytes. The bytes are identical either way and nothing consumes them | Vestigial handler (e.g. former mode-7 step) vs 2 data bytes. Any A9 xx before $C263 would decode the same |
| Why classification is not supported | Uniformity and the non-fill value show the bytes are deliberate, not random. They do not show code rather than data. They restate "an unreferenced RTS", which evidence-policy.md calls insufficient. No consumer or contract distinguishes the roles; a guess would be speculative | One LDA #imm with no reference has no discriminating structure. The mode-table analysis removes the one candidate entry (mode 7) instead of supplying one |
| Reopen with | A table/pointer word for T or T-1, an observed fetch or data read in a new state (e.g. a natural full game, S14), or original source/toolchain documentation | A reference or a fetch/read of $C261; evidence that a mode-7 writer exists |

Revised tests considered and rejected: forcing PC to a residual (artificial execution proves no
structure); random-state sweeps (arbitrary); natural full game (S14) under tracing (~3.3 frames/s,
roughly 2+ hours). No residual is tied to a state it would reach, so S14 is low-yield. It is the
only remaining runtime avenue.

## Other questions from commentary
- 0:$8BE8 (16 B generic data, no reader): already classified; no classification impact. Not pursued.
- Fixed-bank calls into $8000-$BFFF: supported by round-1 runtime evidence (r1-a1/fixedcalls.txt).
- Commentary follow-ups (optional): Mode6_ReturnToTitle / SetupFreeThrowLineup body /
  ShotRelease_SetNonCourtScreen were executed in artificial scenarios only (not natural); note that
  GameMode 6/7 have no natural writer and that ties end the game without overtime.

## Recommendation
Terminal incomplete at 99.99% (13 B Unknown = L-010 + L-011). No disassembly cycle is warranted.
Remaining gates: final editorial audit and verification. No new toolkit issues.
