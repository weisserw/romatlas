# Round 5 redirect handoff (Cowboy Kid, NES MMC3) - attempt r05-a

Status: COMPLETE. Recommendation: **one more short annotation-only cycle for L017**. It has
0-byte gain and only refines labels and extents. After L017, the rejection review below leaves
no avenue with a credible prospect, so the following redirect can be terminal.

## Checkpoint and scope
- **Input:** pass-005 (100.00% classified, 0 unknown). Commentary gate met
  (round-05-commentary.md, audit ok).
- **Bytes:** proposed 0, accepted n/a. The exact unknown complement is empty
  (524304 / 524304 classified).
- **Research directory:** analysis/redirect/r05-a/
  - tools/
    - blockext.py: the r04-a decoder plus E7/E8/FA and DF-termination semantics, and an
      optional position-$14 target.
    - blockext2.py: table length from constraint A, an overlap/gap check, and the text A/B/C
      test.
    - stagemap.py
  - Outputs:
    - blockext.json: an intermediate pass, with E7/E8/FA but before the DF and position-$14
      rules; kept as a negative record.
    - blockext2.json, blockext2_e8.json, stagemap.json, proposed_ranges.txt
    - leads/scenarios .before copies
- **Changes:** static and ROM read-only. No emulator server was started. No change to the map,
  state, source, ROM or toolkit. input/game.nes is unchanged (sha256 f020fe86...). Disk is about
  1.9 GB free; r05-a is 148 KB.

## Question: did the round-5 corrections reopen the failed extent proofs?
Yes, but not by themselves.
- The MessageId reading and the FC/FD branch-position reading were already r04-a premises.
- r04-a deferred applying them to entries 0/1/5/6/8/9 and never ran that test.
- I retrieved the decisive artifact, r03-a scriptext.py, and re-ran it. Its failure rests on two
  wrong premises:
  1. It assumed every script table has 16 words. The index is AreaEventScript, which has no
     fixed count.
  2. It assumed linear $FF contiguity with no command argument lengths.
- Corrected or added facts, all read from source:
  - **Table length from constraint A:** lowest target = table start + 2N.
  - **E7 argument layout:** `E7 sel posA posB`, a branch similar to FC/FD (28:EvtCmd_E7_Purchase).
  - **E8 and FA:** one argument each.
  - **DF termination:** `DF id,1` chains to another script. Any second argument other than 2
    ends the current script, because RunEventScript only runs when EventScriptActive is 1 or 2.
  - **Hard-wired branch position $14:** 28:PlayersSelectButtons_Loop stores CutsceneScriptPos
    #$14 for AreaMusicOrKind 9. This explains the two 6-byte "gaps" in the pair-7 interior
    scripts.
  - **Entry 11 is shared with StageMapTextLists:** 12:DrawStageMapText reads the same table
    at $86F0, and its text-pointer table at $877B is hard-wired in that routine.

## Result (L017, ready)
| Entry (selector) | Script table | Scripts | Text table | Strings, ending before |
|---|---|---|---|---|
| 0 (StageNumber 0, AreaEntryId $FE/$FC) | 16:$9775, 5 words | $977F-$981E | $981F, 25 words | $9851-$9A76, before entry-1 table $9A77 |
| 1 (StageNumber 1) | $9A77, 12 words | $9A8F-$9B21 | $9B22, 22 words | $9B4E-$9E4C, before Stage5EventScriptPtrs $9E4D (L014) |
| 5 (StageNumber 5) | 17:$A2EE, 24 words | $A31E-$A47E | $A47F, 42 words | $A4D3-$A9EA, before Stage8EventScriptPtrs $A9EB (L014) |
| 6 (StageNumber 6) | $AE35, 1 word (its text pointer aliases this table) | $AE37-$AE58 | none (no messages) | the script ends before entry-9 table $AE59 |
| 9 (AreaId $AB) | $AE59, 13 words | $AE73-$AF2D | $AF2E, 23 words | $AF5C-$B240, before entry-10 table $B241 |
| 10 (ScreenSeqState) | $B241, 1 word | $B243-$B244 | $B245, 1 word | $B247-$B259, before Code region 117 at $B25A |
| 8 (interiors, pair 7) | 15:$AE5E, 22 words (4 null) | $AE8A-$AFF7 | $AFF8, 55 words | $B066-$B69B, followed by a word list |
| 11 = StageMapTextLists (pair 6) | 12:$86F0, 15 words | lists (words 0-8) and scripts (words 9-14), $870E-$877A | $877B, 13 words | $8795-$88CA |

**Checks, all passing:**
- **Script tables:** constraint A holds.
- **Decoding:** no undecodable command. Shared starts are decoded command boundaries of the
  enclosing script.
- **Tiling:** the script union ends exactly at the text table (word base+1).
- **Bytes left over:** only three: a single $FF after a halting DF at 16:$9AAB, 16:$9ABD and
  17:$A463.
- **Text tables, constraint B (message ids):**
  - Entries 0, 1, 5, 9 and 10: the MessageId domain is exactly 0..N-1.
  - Entry 8: the maximum id is N-1, and the D6 EntryActorTable ids cover every id except $2C.
  - Entry 11: the union of list text numbers and script ids is exactly 0..12.
- **Text tables, constraints A and C:** A holds, and the $80-terminated strings have no gaps.
- **Coverage of pair 8:** 16:$9775-17:$B259 is now completely tiled by entries
  0, 1, 4, 5, 7, 6, 9 and 10. This includes the whole of regions 1907, 113, 1885, 114, 1886,
  115 and 1905.
- **No Code overlap:** no Code region intersects any proposed range.

**Side finding:** the current SharedTextString at 16:$99D3 is stage-1 message 3, inside
Stage1TextStrings. It is reused by stage 2 word 12, stage 5 word 15, stage 6 word 26, entry 9
word 21 and stage 8 word 12.

**Caveat to record:** D6's no-match fallback value $C9 is larger than the interior text table.
That path is not taken by these scripts.

Exact physical ranges are in leads.json L017 and r05-a/proposed_ranges.txt.

## Rejection review of the remaining avenues (closing)
- **Event-script and text extents** (r03-a entries 0/1/5/6/8/9; L014/L016 remainders).
  - Decisive artifact: r03-a scriptext.py output.
  - What it actually ruled out: only 16-word, linear-$FF tiling.
  - Corrected premises: listed above. Competing interpretation: none survives, since all
    constraints pass for every entry.
  - Outcome: **L017 ready.** The leftover generic parts have no further structure claim:
    16:$9429-$9774, bank 15 outside $AE5E-$B69B, 12:$88CB-$8A54, and the word list at 15:$B69C.
    These are already classified.
- **Stubs 30:$CB82, 17:$B3A8, 17:$B9BD** (0.6-confidence code).
  - Decisive artifacts: the r01-a xref/decode, zero fetches in all coverage files, and the
    r04-a whole-PRG word scan. These rule out a missed table-driven caller, not dead code.
  - Competing interpretation: data. It is unsupported, because the bytes form idiomatic exits
    matching their neighbours' contracts and nothing reads them.
  - The L017 semantics add nothing to this question.
  - Outcome: no discriminating test remains. Keep them; they are classified either way.
- **18:$992F 1-byte pad:** generic data behind a JMP. No consumer. Unchanged.
- **Naming backlog:**
  - About 2500 control-flow local labels and about 620 raw RAM operands were accepted by the
    audit as limitations.
  - Renaming without new semantics would invent meaning.
  - L017 supplies the only new semantics (DF/E7 behaviour, entry labels); these go into its
    commentary step.
- **Stage-6 bosses (S31):** the cited obstacle, an unbounded entry-5 script block, is now
  removed statically. The milestone stays deferred, because no classification or structure
  question depends on it.
- **Text character codes:** not decoded. This is semantic, not structural, and no consumer
  question is open.

## Recommendation
- Run one more cycle:
  1. Disassembly applies L017: re-run the three tools, split the listed Data regions (Static,
     conf 0.9) and verify byte-identical.
  2. Commentary adds the labels and the DF, E7 and position-$14 notes, and relabels 16:$99D3.
- After that, the workflow can terminate: whole-ROM classification is complete and no avenue
  in the review above has a remaining prospect.
