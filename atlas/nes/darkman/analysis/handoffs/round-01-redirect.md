# Round 1 - redirect handoff (attempt r01)

Input checkpoint: pass-001 (maps/pass-001.json, map_sha256 0542e7bc...), 97.33% classified, 6995 unknown PRG bytes
in 179 gaps. Commentary handoff: analysis/handoffs/round-01-commentary.md. No map/state/source changes were made
(redirect writes research and lead records only). Research directory: analysis/redirect/r01/ (tools + evidence).

## Avenues investigated

1. **Bank-6 sound driver dispatch (L001, commentary Q2).** The three `jmp ($000C)` dispatchers index split tables with
   the raw command byte in X, so the real tables are at base+$80 / base+$F0:
   pattern commands $80-$8B at $881F/$882B, order-list commands $F0-$F5 at $8837/$883D, DMC commands $F0-$F3 at
   $8843/$8847. Decoding them gave the following handler entries: F5 -> $8430 (the 29 unknown bytes: "switch order-list pointer"),
   $84 -> $85F8 (6 unknown bytes), and two handlers misclassified as Data by rule A: $8A -> $8714-$871C and
   DMC F3 -> $88EA-$88FC. Runtime: song 9 (Chinatown) order lists end with F5 and its DMC list ends with F3; run_until
   matched pc $8430 and $88EA in bank 12, and 1-frame instruction traces recorded every instruction start
   (artificial scenario: stage RAM patch + health/timer keep-alive, but the music data was not patched). -> **L007**.
2. **Bank-6 music data (L001 pockets).** analysis/redirect/r01/music.py parses songs -> order lists -> patterns using the
   handler-derived lengths: song table $91CC (10 x 10 B), 101-entry pattern pointer table, 97 reached patterns, every parse
   ends exactly at the next structure, and none overlaps code. It covers 1641 unknown bytes in 20 gaps. The pitch-slide table $8E09
   (28 records, loop marker `4C lo hi`, consumer $8616), arpeggio table $8F7D (41 words, operand range 0..40), SFX pointer
   table $8901 (48 words) and note-period table $871D cover a further 223 unknown bytes. -> **L008**.
3. **Unreferenced sound routine.** Bank 6 $8077-$809E is a StopSoundEffect-shaped loop over the $8961 channel map. The only
   `jsr $8077` in the ROM is inside a 20-byte fixed-bank far-call wrapper at $ED96 (unknown, no caller). Both fill their gaps exactly. -> **L009**.
4. **All remaining gaps (commentary Q1 and Q3, L002, L003).** Every gap was inspected with gapview.py (neighbours, references, bytes) and xref.py
   (all classified-code operands and branch targets). Results: no control-flow target from classified code lands in any unknown byte.
   The 54 consumer-referenced chunks (843 B) are small tables between code and data. The L002 twin 544-B pockets are screen maps
   (uniform $01/$37 tile rows plus 32 attribute bytes). L003/bank-2 pockets are tile-map, palette and attribute rows. Bank 0 holds story text.
   Bank 5 holds level-map rows. Bank 1/7 hold pointer lists and attribute tails. Orphan code fragments are listed in L010. Q3: bank 1
   $8FBD is self-referencing pointer and record data, so it is data; bank 4 $B07E is an orphan routine plus a 4-byte table (L010).
   Full ledger: analysis/redirect/r01/ledger.json. -> **L011** (generic data) and **L010** (orphan code).
5. **Rule-A soundness check.** ruleA-scan.txt checks rule-A data regions that start right after code and decode as a short
   legal sequence ending in jmp-to-code or rts. Only the two L007 handlers matched, so no other rule-A regions are suspected by this test.
6. **Q4 (`jsr $8000` in InitSectionMap).** InitSectionMap's only static caller is RunPlatformSection in bank 1 (`jsr $D0DB` at $A8AE; only occurrence of the word $D0DB as a jsr in PRG).
   Observed contexts include bank-1 $8000 (InitPlayer). This is resolved and needs no lead.
7. **L006 (stage 18).** Entry 00 0C 09 shows a briefing first; pressing A starts the construction-site vertical section. This is resolved
   (captures/r01_s18b.png).
8. **Gameplay progression (L005).** Credits reached: WELL PLAYED -> A -> credits -> restart. CONTINUE was exercised (ContinuesLeft $0301 and saved
   stage $04A6). 2-player mode was started (TwoPlayerGame $04E2). Bosses (types 49-52, the section-end records of sections 5/7/11/15 in the bank-4
   spawn lists at $D54C) were spawned **artificially** through a RAM spawn record (spawn.py). This added 76-103 new bank-4 instruction
   starts each (newcov-boss*.json, not yet merged into analysis/observed-contexts.json). A natural walk to the boss column failed:
   the player dies in pits and the camera resets.

## Ready leads (analysis/leads.json)
| ID | What | Expected effect |
|---|---|---|
| L007 | bank-6 handler code $8430-$844C, $85F8-$85FD (unknown); split Data -> Code $8714-$871C, $88EA-$88FC; $874A data | +35 B code, +1 B data, 28 B Data->Code correction |
| L008 | bank-6 music data (songs, order lists, patterns, slide/arp/SFX tables) | ~1864 B unknown -> data (specific roles) |
| L009 | StopSoundEffect $8077-$809E + wrapper $ED96-$EDA9 (Static, no caller) | 60 B unknown -> code (or keep unknown) |
| L010 | orphan fragments b0 $8093; b4 $88E1, $8A2A, $B07E(+table $B0B7), $ADBF, $AE06 | up to 112 B code (+4 B data), reviewer's call |
| L011 | generic-data dispositions for all other gaps (ledger.json) | ~4918 B unknown -> data |
If all are accepted, about 3 bytes stay unknown (lone `rts` bytes $81DA b0, $84CC b6, $EF0D b7; leave-unknown). Ledger totals: code-proposal 210,
data-specific 1641, data-generic 5141, leave-unknown 3 (= 6995).
Each lead carries its physical ranges, bank context, evidence and recipe. The per-range list is in ledger.json (`disposition`, `why`).
The disassembly worker may also merge newcov-boss*.json and the L007 run_until results as artificial observed contexts.

## Leads updated
L001, L002, L003 consumed (superseded by L007/L008/L011). L004 remains ready (labelling, no byte gain). L005 partially-visited.
L006 verified.

## Deferred / rejected avenues
- Natural boss arenas: practical walking died in pits. Missing fact: player X/camera teleport contract (camera, map column
  pointers, metatile decoder state). The boss handlers are already statically classified, so the prospect is coverage only.
- Mask mechanic: the trigger is not identified in code (commentary uncertainty: TimerSet vs mask time, Bonus033B). This is a semantic
  question with no unknown bytes attached, so it is deferred to commentary/L004.
- 2-player alternation: the active-player variable is not identified. This only affects coverage.
- Pattern commands $84/$87/$89/$8A are unused by all 10 songs, so natural execution is impossible from music. The SFX interpreter uses its own format.
  Static jump-table evidence only.

## scenarios.json
Added S-r01-song9-loop, S-r01-stage18, S-r01-bosses (visited-artificial), S-r01-credits, S-r01-2player (partial),
S-r01-continue. The unvisited checklist now contains: natural progression past level 1, natural boss arenas, mask, 2P alternation RAM proof.

## Toolkit
No new toolkit issues found in this redirect. Observation: emulator.run_until is slow (about 100 frames per 30 s call) because it checks
after every operation. That is documented behaviour; the workaround was fast frame-stepping to a known music position first.
Existing NES-001..003 unchanged (analysis/toolkit-issues.md).

## Recommendation
**(a) Run another disassembly -> commentary -> redirect cycle** with ready leads L007, L008, L011 (high), L009, L010 (review-dependent).
Completing them brings the map to about 6992/6995 of the residual. A later redirect only needs to review leave-unknown bytes and any
rejected proposals.
