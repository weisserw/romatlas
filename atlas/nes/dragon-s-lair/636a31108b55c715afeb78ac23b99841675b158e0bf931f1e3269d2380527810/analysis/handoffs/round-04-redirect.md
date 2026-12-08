# Round 4 — redirect handoff (attempt r04-a)

Status: **done.** Ready leads found (L-032, L-033, L-034). No classification change. The ROM is not declared complete.

## Input and identity
- Input: commentary-005. Its map is pass-004 (sha256 365dc240...), 100.00% classified (131088/131088), 0 unknown.
  The unknown complement is empty.
- I changed only research and lead records:
  - analysis/redirect/r04-a/ (README.md)
  - leads.json, scenarios.json, investigation.md, progress.md
  - a TK-006 entry in toolkit-issues.md

  The ROM, map, state.json, source, commentary and toolkit are untouched.

## Findings
1. **(a) Bank 6 $825F-$840F (433 B).** The role is resolved; the code/data decision still holds.
   - **Item tiles (292 B, static).** Each bank-5 item record is 9 bytes: [X lo, X hi, Y, reveal-tiles ptr, collected-tiles ptr,
     attribute bits, kind]. The records are in ItemRecPtrLo/Hi lists at $A2E3-$A51C.
     - RevealItem uses +3/+4. CollectItem uses +5/+6: CheckItemPickup leaves y=2, BoxesOverlap does not touch Y,
       and CollectItem then does iny ×3.
     - Both paths call MapBank6 and then DrawItemTiles, which reads 4 bytes (2x2 tiles) from (SrcPtr). That means
       bank 6 by construction.
     - All 62 records point at 4-aligned quads inside the range. The pointers form per-record slot tables:
       - level 1: reveal $825F, collect $8287
       - level 2: reveal $82D9, collect $8305
       - level 3: reveal $8331, collect $8399
       - level 5: collect $8404/$8408
       - levels 0 and 5: blank quad $840C (FF ×4)
     - A reveal pointer of $0000 marks an item that is visible from the start. Such an item is never revealed, and
       InitLevelItems keys the hidden state on byte 4.
     - Artifact: item_walk.out.
   - **Level-1 strip rows (30 B).**
     - Lvl1StripFrames has 26 records, which is exactly the index domain 0-25 of strip scripts $92E2/$9307. Its
       records point at 2-byte rows $82B5-$82C4 and $82CB-$82D8 (strip_walk.out).
     - Level1ColumnUpdate/2 reads these rows in the NMI without switching banks.
     - An **artificial** L1 read watch (rw_b6_L1.json) saw reads at exactly those 30 addresses, all physical bank 6.
   - **No reader found** (all format-consistent; not claimed unused):
     - unreferenced quad slots: L1 reveal 1/3/6/8, L2 reveal 3/5/6/9/10, 14 L3 reveal slots, and $83FD-$8400
     - the strip-row prefixes $82AF-$82B4 and $82C5-$82CA (same tile pattern, never read)
     - $8401-$8403
   - **Map defect:** region 2546 says the area holds "the lists they [the level descriptors] point to". That is
     wrong: those lists are at $FEC9-$FF61 and $84E4/$8514. The LevelDesc0 note "no consumer was found" is also
     outdated.
   - **Static search (b6_static_scan_raw.out):**
     - No bank-6 or fixed-bank operand or immediate pair points into the range.
     - Bank-4 immediate pairs are false positives; those operands are now symbolic.
     - Raw words point into the range only from Lvl1StripFrames and the item records. The other hits are CHR or
       tile data, or fall mid-instruction.
     - None of the screen-piece (DrawScreenRect), VramBlockTable or checkpoint-list entries points into the range.
2. **(b) Bank 5 $8878/$8886.**
   - **The L-028 premise was wrong.** Hit_Class28_PairFound ($C765-$C775) subtracts 4 from VramAddr before it reads
     the VRAM word at +2/+3. So the entries are [VRAM, X limit], starting 2 bytes before each base (hit28_rewalk.out):
     - level 0: $887A-$8885, 3 entries, VRAM $234D/$234E/$234F (matching the three drawbridge counters)
     - other levels: $8888-$898B, 65 entries
   - The **natural** read watch (rw_b5_nat.json; options → START, no edits) saw reads of $887A/$887B and never of
     $8878/$8879.
   - Only the 2-byte words $8878-$8879 and $8886-$8887 still have no reader.
3. **Natural bank-6 "hits" at $8400-$840F are page-cross dummy reads.**
   - Source: CopyXToPpu reading from Level0AttrRows $84E4 with y ≥ $1C, at PC $FB9A, called from
     LoadLevel_SingleScreen.
   - Evidence: attrib_nat8400b.json, plus probe_desc.py showing VramAddr=$84E4.
   - These are not a consumer. Filed as TK-006: Read events do not mark dummy reads.
4. **(c) Sampled map-evidence vs source inconsistencies** (not exhaustive; 1040 headers all agree on kind):
   - The CollectItem doc gives the record layout wrong (+3/+4 tiles, +5 attr, +6 kind). The correct layout is
     +5/+6 tiles, +7 attr, +8 kind, with +3/+4 as the reveal pointer.
   - Region 2437's evidence says "record layout not established", but Lvl1StripFrames is documented and its
     extent is exactly 78 B.
   - Lvl1_StepStripA says the bank is "presumably bank 6 (not traced)". That is now traced.
   - The map label Bank6_Entry8029 is stale; the source calls it LevelIntroScreen.
   - Region 2546 (finding 1).
5. **Runs not productive.**
   - The L2/L3 god routes (60 blocks) stayed at CameraX 0 and recorded no reads (run_b*_L*.out).
   - I stopped the batch after the natural route. The attract, L0 and L5-L7 runs had little value, and tracing
     runs at about 3 frames/s (TK-004).

## Ready leads (analysis/leads.json)
- **L-032 (medium):** correct region 2546's evidence and split $825F-$840F into the item tile-quad tables, the
  strip rows and the generic residue. Recipe:
  - re-run item_walk.py and strip_walk.py;
  - check DrawItemTiles after MapBank6;
  - split with Static provenance (0.9 for anchored tables, 0.8 for the residue).
  - Optional: an artificial L3 item read watch.
- **L-033 (medium):** re-split map regions 3316-3319 into:
  - 84104+2 generic
  - 84106+12 Hit28SpotsLevel0
  - 84118+2 generic
  - 84120+260 Hit28SpotsOther

  The code immediates become label+2. Re-run hit28_rewalk.py.
- **L-034 (low):** commentary and evidence text fixes, listed as (c) in finding 4. Optional: split region 2437
  (frames / scripts / step lists).
- L-028's history now records the corrected premise. Its ScoreDigitColumns part stands.

## Decision
**One narrow disassembly → commentary cycle is warranted, then the final editorial audit and acceptance.**
- L-032 corrects map evidence that is provably wrong.
- L-033 corrects a 2-byte boundary error in applied regions.
- Only the disassembly phase may edit and checkpoint the map; commentary then fixes the related docs (L-034).
- I plan no further redirect research unless that cycle raises new questions.

## Rejection review (compact; evidence-policy.md; may be terminal)
| Candidate claim | Decisive evidence | What it rules out | Strongest competing reading | Outcome |
|---|---|---|---|---|
| $825F-$840F "level-descriptor lists" (old 2546 evidence) | descriptor walk ends at $825E; list pointers go to $FEC9-$FF61/$84E4/$8514 (source LoadLevel, item_walk.out) | descriptor role for every byte in range | none | rejected → L-032 |
| Unreferenced quad slots / strip prefixes / $8401-$8403 as live data | complete pointer sets: all 62 item records and all 26 strip frames (item_walk.out, strip_walk.out); no other raw word or operand into them (b6_static_scan_raw.out) | reads by the known consumers | slots for removed or edited items (per-record table layout) | generic, format note, not claimed unused; no further method beyond a full-game read watch with little prospect |
| $8878-$8879 / $8886-$8887 read | base immediates $C718/$C723, forward walk, −4 step; natural watch never read $8878 | reads by Hit_Class28 | leftover limit words of a longer list | generic 2-byte words (L-033) |
| Natural $8400-$840F read = consumer | PC $FB9A, VramAddr $84E4, y ≥ $1C (page-cross dummy) | consumption of $8400-$840F by CopyXToPpu | none | rejected; the bytes are still covered by the item quads $8404/$8408/$840C |
| Code instead of data for $825F-$840F | consumers read the bytes as tile numbers; existing unofficial-opcode decode statistic | code role | none | data role confirmed |

Premises reused from r03-a are unchanged, except L-028's alignment, which I corrected here with a stated
discriminating test (the −4 step plus the natural read). The r03-a review of the other reduced-confidence windows
(bank 3 $848B, bank 4 $83D7/$8F87, bank 5 $B669/$B6C9/$BFC9, bank 6 $B7C2/$B962/$BFE2, $FFF8) is reused: no new
evidence bears on them.

## Items for the final audit
- From commentary round 4: 361 mechanical local labels, and record internals documented only by range.
- The L-034 text fixes. Optionally rename the item-record lists per level in bank 5 ($A2E3-$A51C).
- Toolkit: TK-006 added (dummy reads are indistinguishable). TK-004/TK-005 still limit how broad read watches can be.
