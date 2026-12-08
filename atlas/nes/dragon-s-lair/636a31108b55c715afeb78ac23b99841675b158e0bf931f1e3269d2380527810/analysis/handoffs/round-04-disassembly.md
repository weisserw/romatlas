# Round 4 — disassembly handoff

Status: **done (narrow map pass).** Every byte is still classified (0 unknown). The ROM is not declared
complete: the commentary refresh of the changed regions and the final editorial audit remain.

## Scope
- Input: pass-003 map / commentary-004, 100.00% classified, 0 unknown. Handoff round-03-redirect.md and
  analysis/redirect/r03-a/ records.
- Applied ready leads L-028, L-029 (map part), L-030, L-031. No startup re-exploration, no classification change.
- Records in traces/round-04/:
  - scripts/apply_pass004.py (dry run apply_pass004.dryrun.out; apply apply_pass004.out)
  - scripts/god_run.py, scripts/rpc2.py: replay copies of the r03-a scripts (output dir / workspace path only)
  - l3_boss/l1_traverse/l2_traverse .out and _cov.json; replay_compare.out
  - stale_consumers.out, stale_comments.out (+ scripts) for L-030 verification
  - changed_regions.tsv (every new/edited region with its lead); counts.out

## Checkpoint and verification
- Checkpoint **pass-004**: maps/pass-004.json, generated/pass-004, analysis/pass-004-verification.json.
  ok=true, byte_identical=true, map sha256 365dc240ee5497d918b07be1a534059f63a1368a6ce06ac4a4cfaaacec11e310.
- map.validate ok; analysis/state.json saved; maps/current.json exported (identical to pass-004).
- input/game.nes unchanged (sha256 636a3110...).

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

| Area | Code | Data | Unknown |
|---|---|---|---|
| header | 0 | 16 | 0 |
| bank 0 | 0 | 16384 | 0 |
| bank 1 | 0 | 16384 | 0 |
| bank 2 | 0 | 16384 | 0 |
| bank 3 | 1583 | 14801 | 0 |
| bank 4 | 9438 | 6946 | 0 |
| bank 5 | 188 | 16196 | 0 |
| bank 6 | 482 | 15902 | 0 |
| bank 7 | 15004 | 1380 | 0 |
| Total | 26695 | 104393 | 0 |

Regions 1040 (Code 848: 615 Observed / 233 Static; Data 192). Observed code bytes 18650 -> 22058 (execution
provenance is a separate metric; the new bytes are artificial-scenario observations).

## Leads
- **L-028 verified/applied.** Checked in ROM: $FFFF at $8884 and $898A, strictly increasing limits, list bases only
  from immediates at $C718/$C723, `lda ScoreDigitColumns,x` at $8858 with index domain 0-14; no operand or
  immediate-pair reference to $8878-$8889. Regions 2513 + 3096 replaced by (bank 5, Data, Static):
  - 84089+15 $8869-$8877 **ScoreDigitColumns** (0.9)
  - 84104+4 $8878-$887B unreferenced spot-format record [X $0068, VRAM $234D] (0.8, no label)
  - 84108+10 $887C-$8885 **Hit28SpotsLevel0** (2 records + $FFFF) (0.9)
  - 84118+4 $8886-$8889 unreferenced spot-format record [X $0058, VRAM $234B] (0.8, no label)
  - 84122+258 $888A-$898B **Hit28SpotsOther** (64 records + $FFFF sentinel) (0.9)
  The unreferenced records are described as having no known reader; "unused" is not claimed.
- **L-029 map part applied.** "[L-029] NATURAL bank-6 read evidence (R03A-S1 ...)" prefixed to regions 2546
  (LevelDescPtrLo/Hi $81E2/$81EA), 2549 (PalettePtrTable $8798) and 2556 (LevelMusicTable $BE93).
- **L-030 verified/applied** for 28 regions (2513 is covered by L-028). Each named consumer was checked against
  instruction references in commentary-004 or the documented indirect path (e.g. Level0/7AttrRows via LevelDesc0/7
  bytes 2-3 = $84E4/$8514, checked in ROM). New evidence: "[L-030] ... the region contains: ..." followed by
  "Previously: <old text>". Bounds, kind and confidence are unchanged. The old text is retained, so a plain substring
  search for "consumer not established" (r03-a stale_evidence.py) still lists these 28 regions.
- **L-031 verified/applied.** All three r03-a god_run.py routes replayed: logs and coverage (offsets and hit counts)
  identical to r03-a. The replay union contains exactly the lead's 1644 Static opcode offsets, with 0 fetches outside
  Code. Every offset is an instruction start of its Static region (decoded with the region's own context).
  3408 bytes moved Static->Observed (bank 4 2587, bank 5 14, fixed 807); 41 regions split into 111 at instruction
  boundaries. Evidence prefix "[L-031] ... ARTIFICIAL scenarios R03A-S2/S3/S4 ... Natural reachability NOT claimed".
- Produced: none.

## Changed regions for commentary (traces/round-04/changed_regions.tsv)
- Bank 5 $8869-$898B: the map now carries labels ScoreDigitColumns, Hit28SpotsLevel0, Hit28SpotsOther at region
  starts. Remove the 3-byte "5E 23 FF FF" note and region header; describe $8878/$8886 as unreferenced spot-format
  records (no known reader, not claimed unused).
- L-029: replace the "assumed/presumably bank 6" wording (header, 05_bankctx, PlayLevelMusic, LoadPalettes) with the
  natural R03A-S1 observation.
- L-031: 111 code regions from 41 split Static regions now have new headers (Observed/Static runs). Mostly bank 4
  level-event code ($8127-$8199, $8241/$826B, $8408 area, $87C8, $8B53, $8FAB/$8FF5/$90C5/$925F, $99AB, $A818/$A8C8),
  bank 5 $87EA area, fixed bank ($C282, $D01A, $D2F9, $D464/$D476, $D853/$D8B6, $DA82, $E8E5, $F10C, $F22F, $F3F4,
  $F422, $F5BA/$F5FA/$F62F, $F6E5/$F6F8, $FA15). Comments should state artificial provenance only.
- L-030: evidence text only; no source-structure change.

## Remaining
- Commentary refresh for the above, then the final editorial audit (items carried from round 3: mechanical local
  labels, numeric actor-state pointers, record internals by range).
- Open questions (unchanged): natural entry of unreferenced Static routines; StepList_8742 loader; level-3 exit after
  forced defeat; 2-player alternation (deferred).
- Toolkit: no toolkit issues found (analysis/toolkit-issues.md unchanged).
