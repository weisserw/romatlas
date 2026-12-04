# Round 3 disassembly handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Status: every byte now has a structural classification. The ROM is **not declared complete**: the 35 new regions
still need commentary (full current-source readability/editorial gate), and the coordinator must review the
judgement classifications below.

## Scope
- This was one disassembly pass consuming the round-2 redirect leads L-015..L-019 (analysis/handoffs/round-2-redirect.md,
  analysis/redirect/r2-a1/proposals.json), plus a re-review of the 18 bytes that r2-a1 retained as unknown.
- Input: pass-003, restored from analysis/state.json. All 682 existing regions were preserved; 35 were added (717 total).
  A backup of the input state is at scratch/state.pass-003.bak.json.
- No gameplay runs. The ranges have no caller, pointer or selector, so play cannot fetch them. All major milestones
  were already visited (analysis/scenarios.json unchanged).

## Checkpoint and verification
- **pass-004**: maps/pass-004.json, generated/pass-004, analysis/pass-004-verification.json.
  - Result: ok=true, byte_identical=true, map sha256 6f8bbc1fd13bd1442c139f5faa2175e85369c26f3b0e931702e26f73640c7856.
  - maps/current.json is identical to it, and input/game.nes sha256 is unchanged (7d473354...).
- Independent checks (analysis/scripts/round3/):
  - build_r3.py asserts 0 overlap with the existing map. For every Code row it also asserts official opcodes only and a
    linear decode that ends exactly at the range end on rts/jmp. The one exception is P06b, which ends on
    `jsr PrintInlineText`, followed by the parsed 28-byte inline string.
  - tkdecode.py cross-checks with the toolkit's analysis.decode: all 23 Code regions end exactly at their boundaries.
  - map.annotate accepted all 35 regions, and map.validate returned ok.
  - rom.regions reports 0 unknown gaps.
- Per-bank counts: analysis/progress.md (Round 3 section) and analysis/round-3-stats.txt.
  - Totals: Code 17286 B, Text 8916 B, Data 235958 B.
  - Provenance: 176 Observed and 541 Static regions. All round-3 additions are Static, with reachability not claimed.

## Lead outcomes
| Lead | Outcome | Bytes | Notes |
|---|---|---|---|
| L-015 | verified | 181 Code + 28 Text | Coherent routines with current-build contracts (conf 0.6-0.75). The bank 12 text decodes as $B2 dictionary ref + AT 06 00 + "PRESS BUTTON TO RESTART" + 0. |
| L-016 | verified (conf 0.5) | 77 Code | Stale older-build copies. Rule: aligned, complete sequences ending in rts that are byte-identical (except targets) to live code are instruction encodings. The evidence notes that the $D3A7/$CDF6 targets are mid-instruction in this build. |
| L-017 | verified | 12 Code | rts / clc-rts gaps inside contiguous code streams. The claim rests on position, a classified idiom and the absence of a data consumer, not on a lone return opcode. |
| L-018 | verified | 45 Data | $D61C, $FFF6-$FFF9 and bank 13 $A2F8-$A31F. Generic; no role claimed. |
| L-019 | deferred | 0 | Labels/extents only. The table starts sit at the ends of L-010 scene-package regions, so a merge would change accepted extents. Left for commentary. |
| L-020 (new) | verified | 18 Data | Review of the r2-a1 retained bytes (below). |

## Remaining unknown ranges
None.

The weakest classifications, which the coordinator or commentary may challenge, are:
- the 18 L-020 bytes (conf 0.4-0.5);
- the 77 B of L-016 stale code (0.5);
- the 12 B of L-017 (0.5-0.6).

## Rejection review: r2-a1's 18 retained bytes (R01-R08 → L-020)
- **R01-R04: lone $00 at bank 11 $B49F and bank 13 $A2CF, $A2F2, $A2F7.**
  - r2-a1 claim: code (BRK) and data cannot be told apart.
  - Decisive evidence:
    - The IRQ/BRK vector is $C0DF, a bare RTI.
    - None of the 7870 classified instruction starts is a BRK.
    - Each byte follows an unconditional rts.
    - No reference reaches these bytes (refscan.py).
  - What it rules out: a functional code role for the byte. A BRK would only re-enter at byte+2, and nothing in the engine
    uses BRK.
  - Competing reading: assembler separator or fill. This is a semantic question, not a code-versus-data question.
  - Decision: generic Data, conf 0.5, meaning not claimed. The r2-a1 premise "no precedent of a 1-byte separator" is a
    semantic requirement that the policy does not impose. Five 1-byte $00 Data regions already exist in classified packages.
- **R05: $F799 ($C0).**
  - It is the orphan high operand byte of a stale `jsr $C09E` (copies.txt).
  - No instruction can start there consistently with the aligned code from $F79A.
  - Decision: generic Data, conf 0.45.
- **R06 $F7ED-$F7EF and R08 $F87B-$F87F: truncated stale stubs.**
  - Both are instruction-shaped: `jsr $C08F` and `lda #2 / jsr $A265`.
  - Their fall-through would enter InstrumentTable (consumer-defined) or the $FF fill.
  - r2-a1's objection is still valid against a Code claim, since such a region would assert fall-through into data.
  - It does not make code-versus-data materially ambiguous: these are non-functional residue bytes of the current program.
  - Decision: generic Data, conf 0.4. The competing "truncated stale code" reading is recorded in the region evidence.
- **R07 $F870-$F874.**
  - $F870 is orphaned because its opcode position belongs to InstrumentTable.
  - $F871-$F874 decodes as `sta $FFFD / rts`, a 2-instruction tail with no recoverable start.
  - Decision: generic Data, conf 0.4, with that reading recorded.
- Revisit trigger: a reader or consumer for any of these bytes, or an older-build image showing a code role.

## Deferred work
- **Commentary:** comment and name the 35 new regions, especially SndPlayEffect $F8F0, the old square case $F985,
  SndDelay/SndEnableApu $F9FC, Text_PressButtonToRestart $96FA, and the bypassed GatherBattleArmies block $9C87.
  L-019 frame-table labels and extents are also left for commentary.
- **Final editorial audit and coordinator review** of the judgement classifications (L-016, L-017, L-020) before any
  completion decision.
- **Reachability:** S-014 rescue run, still deferred. No round-3 range is reachable by known callers.
- **Housekeeping note:** while stopping the round-3 server I used a broad `pkill -f 'romatlas serve'` pattern. No other
  romatlas serve process was visible afterwards. If a concurrent workspace's server stopped unexpectedly around this
  time, this may be the cause.

## Toolkit
No new toolkit issues found in this pass. TI-001..TI-004 are unchanged and none blocks work (analysis/toolkit-issues.md).

## Coordinator review correction (appended; supersedes pass-004 as the round-3 output)
- Finding accepted: the L-020 R06/R07/R08 instruction fragments were inconsistent with L-016.
  - The earlier objection, that a Code region would assert fall-through into data, does not apply to a structural
    stale-residue claim. L-016 already accepts code that cannot work.
- Changes (analysis/scripts/round3/fix_r3b.py):
  - The Data regions $F7ED(3), $F870(5) and $F87B(5) were removed.
  - Added Static Code, conf 0.4, stale/non-functional/unreferenced:
    - $F7ED-$F7EF jsr $C08F;
    - $F871-$F874 sta $FFFD / rts;
    - $F87B-$F87F lda #2 / jsr $A265.
  - Added generic Data, conf 0.45: $F870 (orphan operand byte).
  - The toolkit accepted all three code regions, including the two that have no terminal instruction, so no toolkit
    constraint applies. analysis.decode confirms the boundaries.
  - Unchanged: $F799 (orphan operand byte, Data) and R01-R04 ($00 separators, Data).
  - Net: 12 B Data -> Code. L-020 is now 12 B Code + 6 B Data.
- Checkpoint **pass-005**: maps/pass-005.json, generated/pass-005, analysis/pass-005-verification.json.
  - Result: ok=true, byte_identical=true, map sha256 0201ad259ab32fbb72b6306619ccff5234a2dc411a28ab92a6dc2b954856cc3d.
  - maps/current.json is identical to it, and input/game.nes is unchanged.
  - ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- L-017 confirmation: L-017 per-byte structural reasons (round 3, coordinator review). Each byte lies between classified instruction starts in a contiguous code stream, so there is no room for a multi-byte data object, and no data consumer reads it.
  - $C4EC, $C4ED: dead duplicate rts x2 directly after WaitFrame's rts $C4EB; the next byte, $C4EE, is classified code. This is the duplicate-epilogue idiom of the classified rts-rts pairs $F9CA/$F9CB, $F9E2/$F9E3 and $F9FA/$F9FB.
  - $CE2F: the third of a run of 1-byte rts routines. $CE2D (ObjOp62_Halt) is table-referenced and $CE2E (ObjStepHook) was observed; $CE2F has the same 1-byte form and is followed by code at $CE30.
  - $D1C4: dead rts after the tail jump `jmp AdvanceScript` ($D1C1) that ends handler $D1BA. It has the same form as the classified rts-after-jmp at $E59D, $85D8 and $9F34.
  - $D390-$D391: a complete 2-instruction `clc / rts` return-false stub after SampleObjInput's rts $D38F, before code $D392 (same idiom as $D299).
  - $E3C6: dead duplicate rts after rts $E3C5, before code $E3C7 (duplicate-epilogue idiom as above).
  - $E599: dead duplicate rts after the observed 1-byte routine $E598, before code $E59A.
  - $E59E: second dead rts after `jmp $C6F4` ($E59A) / rts ($E59D), before code $E59F (rts-after-tail-jmp idiom).
  - $E7C0: dead duplicate rts after rts $E7BF, before code $E7C1.
  - Bank 11 $B4A0-$B4A1: a complete `clc / rts` return-false stub between code $B49E and the stale code $B4A2 (same idiom as $D299 and $A2CD).
  None was dropped. Every byte has a positional constraint (classified code on both sides) and a matching classified idiom, not just the bare return opcode. The weakest are the rts-after-rts bytes ($C4EC-$C4ED, $E3C6, $E599, $E7C0); their precedent is the classified pairs in SndPlayNote.
- The housekeeping note above also applies to this correction: `pkill -f` patterns matched my own shell (exit 144).
  No other romatlas serve process was running afterwards.
