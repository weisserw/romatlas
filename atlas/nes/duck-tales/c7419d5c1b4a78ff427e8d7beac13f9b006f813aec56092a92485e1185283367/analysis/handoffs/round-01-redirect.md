# Handoff: round 1 redirect (attempt r01-a)

- Status: **COMPLETE** (not interrupted). Input checkpoint `round-01-disassembly` (43.01%, 74,703 unknown).
  No map/source/state changes; research only. Research dir: analysis/redirect/r01-a/.
- Result: every unknown byte except 2 now has an evidence-backed proposed structural role:
  **73,710 B data + 991 B code (876 B return-contract/jump-table code; 115 B uncalled routine candidates incl. $C2C8)**;
  2 B retained unknown (bank 3 $8512-$8513). Ledger: [unknown-ledger.json](../redirect/r01-a/unknown-ledger.json)
  (tiles the exact complement; regenerate with tools/ledger.py).
- Recommendation: **another disassembly round** consuming the ready leads below, then commentary, then redirect.

## Avenues investigated (methods/findings)
1. **CHR record lists (static decode)**. All 11 UploadChrSet lists ($C358/$C363 → first list $C36E = end of hi
   table) and 32 StreamChrStep lists ($C563/$C583 → $C5A3) decoded. Source pages: bank 0 all 64 pages, banks 1-2
   $80-$B2, bank 3 $A9-$B2, bank 4 $BF → 17,664 unknown bytes, all whole pages. [chr_lists.json](../redirect/r01-a/chr_lists.json), tools/chr_lists.py.
2. **LevelGfxBank tables**. LandGfxBankTable $DA10 = 01 02 02 03 03 01 00 03 03; GetMetatilePtr index =
   (mask bit<<8 | n)*4 + $B300 → $B300-$BAFF exactly; block tables $BB00-$BFFF. Banks 1,2,3 pages $B3-$BF are the
   only non-CHR pages there. Open semantic oddity: entry 6 (map 6) = bank 0 although bank 0 $B3-$BF are CHR pages.
3. **Bank 4 screens/messages**. 10 layouts ($CE57/$CE61/$CF7F/$CF89; data $CE6B-$CF7E fits exactly) use screens
   0..199, all present → screens $8000-$B83F; $B840-$B887 record-sized pad; message ptrs $B888/$B89A x18 (first
   target = table end), messages to $BC48, fills, debris tables, CHR $BF00. Bank 4 $BE73-$BEAA is code (see L-R2-01).
4. **Bank 3 sound**. SoundHeaderTable $8A40 = 56 words, lowest target $8AB0 = table end; streams to ~$A8F2, pad to $A8FF.
5. **Bank 5 sprite tables**: frame lists/ptrs, layout lists/ptrs, anim scripts/ptrs tile $823B-$B2E6 with each
   pointer table's minimum target equal to the previous table end; fill to $B37F. DrawScreenText lists ($BAFA/$BB06
   x12) parse contiguously $BB12-$BFDE (+ list 5 $B9F0-$BAA7). tools/text_lists.py.
6. **Bank 6 spawn data**: SpawnPtrTable $B050 (10x9), per-map 5-list sets contiguous $B205-$BE15, templates
   $BE16-$BFF9 (max id $78); timed-spawn tables $B164-$B204; 22 small handler tables (consumer refs) + 3 $FF fills.
7. **Bank 7 gaps**: tables with consumer refs (tools/gaps.py 7); SectionScrollSteps word table $CA2A (16 entries,
   jmp ($0000), lowest new target $CA4A = table end) → step routines $CA4A-$CC84 decode contiguously to table $CC85.
8. **Return-contract continuations**: round-1 descent stopped after callees that do return (TaskYield-based
   DeathPause/WaitFrames, ShowEndingScreen's tail jmp BankSelect, D068→bank4 $BD80 rts, $F855, SpawnDropAndReplaceBlock).
   tools/mini_descent.py 7 D6CE adds only the gap bytes, no invalid opcode.
9. **Runtime (artificial, bounded)**: E1 $7E=$80 → respawn path $DC68-$DD22/$DD4E executed ([exp_death_80.txt](../redirect/r01-a/exp_death_80.txt));
   E2 $A0=$1F,$5D=1,$A4=$80 → final sequence ($BE73-$BEAA, $D6CE-$D6E3 executed), then final Transylvania
   (Land 1, BottomExitFlag) ([exp_final_a.txt](../redirect/r01-a/exp_final_a.txt)); E3 camera-preset warps did not reach boss rooms ([exp_preset.txt](../redirect/r01-a/exp_preset.txt)).
   Scenarios updated (S04 attempted, S05 attempted, S07 visited).

## READY leads (analysis/leads.json)
| ID | Range | Evidence | Recipe / effect |
| --- | --- | --- | --- |
| L-R1-01 (updated) | bank 3 $896B-$BFFF | items 1,2,4 | annotate 6 data groups per ledger; 13,973 B data |
| L-R1-02 (updated) | banks 0-2 + bank 4 data | items 1-3 | annotate CHR pages, metatile/block tables, screens/messages/fills; 37,646 B data |
| L-R1-05 (updated) | bank 5 $823B-$BFFF data, bank 6 $B048-$BFFF | items 5,6 | annotate per ledger; 18,894 B data |
| L-R1-04 (updated) | bank 7 tables + $CA4A-$CC84 | item 7 | 2,437 B data + 571 B code; reviewer decides uncalled candidates $C183-$C196, $C24F-$C266, $F321-$F32F, $FF8D-$FF9E (77 B), $E521-$E528 (8 B, weakest) |
| L-R2-01 (new) | $D6CE, $DC68-$DD22, $DD4E, $E1EC, $E8DF, $FD96, bank4 $BE73-$BEAA, bank6 $8893 | items 8,9 | Static code (+Observed under artificial E1/E2 only); 305 B code |
| L-R2-02 (new) | bank 6 small tables/fills | item 6 | Static data; 760 B |
| L-R1-06 (updated) | $C2C8-$C2E5 | no caller found | structural code (complete dispatcher contract) or keep unknown; 30 B |
| L-R1-03 (updated, reachability only) | bosses/ending | E1-E3 | see deferred |

Exact per-range list with notes and lead IDs: unknown-ledger.json (`lead` field).
Descent improvement for disassembly: treat jsr TaskYield/WaitFrames/DeathPause and tail `jmp BankSelect` as returning.

## Deferred avenues (reasons)
- Bosses (S04): preset warps reach the exit sections but not the boss rooms; the trigger needs player XHi/ScrollPage at
  ExitScreen ($D052 = 04 05 05 04 04) in ExitSection ($D04D). Reachability only: no classification depends on it.
- Ending screen (S05): E2 reached final Transylvania but needs play/routing through the final climb/boss; same reason.
- $8512-$8513 (bank 3): `lda #$07` immediately overwritten before ResetNoteEffects, no entry; code vs padding stays
  ambiguous (negative evidence: no reference, no effect).
- Semantics (map 6 bank 0 conflict, sound stream format, bank-5 UI table meanings): not needed for classification;
  generic data plus notes are enough.

## Toolkit
No new toolkit issues found in this phase (the 1M-operation step budget is documented; worked around with 20-frame steps).
Existing TK-001/TK-002 unchanged: analysis/toolkit-issues.md.
