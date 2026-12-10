# Round 1 redirect handoff (attempt r01-a)

- Input checkpoint: **pass-001** (map sha256 7600adb0...), commentary round 1 (readability complete).
  Classification unchanged by redirect: 87.63% (229740/262160; 32420 unknown). ROM, map, state,
  source and binary untouched; only research/lead/scenario records were written.
- Research directory: analysis/redirect/r01-a/ (match.py byte-copy finder, xref.py reference
  scanner, sndwalk.py sound-stream walker, pw.py / pw_ending.py / sndtest.py bounded runtime
  scripts, ledger.json exact unknown complement with dispositions, screenshots, trace results).

## Scope
All 32420 unknown bytes (21 ranges) were inspected against the commentary questions RQ-1..RQ-5
and leads L-001..L-007. Every range now has a ready-lead disposition (ledger.json sums to 32420).

## Key findings
1. **Build-leftover images explain ~87% of the unknown bytes.** 16K bank 1 $84F8-$BFFF is a
   byte-exact copy of 16K bank 2; 8K bank 3 == 8K bank 5; 8K bank 7 == bank 5 from $A537;
   8K bank 5 $A790-$B863 and 8K bank 11 $A1CF-$B863 == 8K bank 9 except one byte ($B293,
   identical in all four copies -> an older bank-9 build). Each copy starts exactly where the
   owning bank's consumer-anchored content ends and cuts through source instructions/records.
   The phase-1 "code-like routine at $A78D" is a splice of a sound-stream end (F9 0C FF) and the
   copy (refuted).
2. **8K bank 5 $A000-$A78F is live sound data** (the commentary note "sound code addresses only
   $8000-$9FFF" is wrong): MusicHeaderPtrs[9]=$A002, SfxHeaderPtrs -> $A099..; the stream walker
   reaches a contiguous run $9967-$A58F across the 8K boundary and ends at $A78F.
3. **RQ-1 resolved**: CmdHandlers targets $856C (F4/F5 direct period, 3 bytes), $85B0 (F6 timer),
   $8681 (FD slide) are complete handlers; $85A0-$85AF is an 8-word table of channel note-play
   re-entry points (all existing branch labels). F5/F6/FD occur in real sound data; the $8681 handler was observed executing in the sound test (password 1965, track 6).
4. **RQ-2 resolved**: bank-7 $A000-$A536 = ScreenCNametable tail + 2 palettes + 1K nametable +
   2 palettes for LoadEndingScreen1/2; exact tiling equals the bank-7 vs bank-5 difference; the 9425 ending run read every byte $A000-$A536 (and nothing else in bank 7 except $BFFF), with no fetches.
5. **RQ-3 resolved**: bank-11 $A000-$A14C = weapon-icon 27-byte records (tail), $A14D-$A1CE =
   16 contiguous hitbox lists; ends at the last bank-9/11 difference.
6. **RQ-4 resolved**: $8484/$84BE are two 29-word per-scene tables (CheckHiddenItems), ending
   where the stale copy begins; identical to bank 0's $847D table.
7. **L-004/L-005 fragments**: all structurally tied to classified code (parallel handlers,
   fall-through/branch into classified code, ObjMoveDown1 twin of ObjMoveUp1, push/pop pair,
   dead RTS after JMP x6, dead duplicate JMP, self-contained divide-by-10).
8. **RQ-5 / L-007**: passwords confirmed with natural inputs (S-009/S-010): 5431 -> scene 6 dino,
   6425 -> scene 26 dino, 9425 -> ending credits. Password UI: Up/Down digit, Left/Right cursor.

## Ready leads produced (analysis/leads.json)
| Lead | Bytes | Claim |
|---|---|---|
| L-008 | 120 | bank-2 sound command handlers + note-entry table + shift helper |
| L-009 | 1335 | bank-7 ending screen nametables/palettes |
| L-010 | 1936 | bank-5 sound stream data |
| L-011 | 28162 | five stale duplicate images (recommend generic Data; mirror alternative for 16K bank 1) |
| L-012 | 116 | bank-1 hidden-item per-scene pointer tables |
| L-013 | 463 | bank-11 weapon-icon records + hitbox lists |
| L-014 | 265 | bank-4/3 unreferenced object-engine code + dead RTS |
| L-015 | 23 | fixed-bank dead JMP/RTS + divide-by-10 |

L-001..L-005 marked superseded (attempt history appended); L-007 partially verified.
If all are accepted, the ROM would be fully classified (32420 bytes).

## Commentary corrections to carry forward (not classification)
- SfxHeaderPtrs region (80 B) actually = 26 words (entries 25/26 point at a stream), plus the
  track-11 "silence" header at $8BBE and stream $8BD7; VolumeEnvelopePtrs (4768 B) also holds
  music streams; HitboxListPtrs (8090 B) should end after 34 words ($80A9).
- Sound test (password 1965) tracks 12+ index past MusicHeaderPtrs into SfxHeaderPtrs.
- PasswordEntry: after `jsr EndingSequence` the code falls into another `pla` (stack bug if it
  ever returned).

## Deferred / rejected avenues
- Natural boss defeat / full playthrough ending: not needed for any remaining structural
  question; ending screens are reached via the 9425 cheat. Deferred, not exhausted.
- Exact semantics of hitbox box fields, sound command F6 timer and the unused stream at
  $A590-$A5B2: meaning-level only; classification does not depend on them.
- No rejection review needed (non-terminal handoff).

## Recommendation
(a) Run another disassembly/commentary/redirect round with ready leads L-008..L-015.
No blockers. Toolkit: no new issues found in this redirect.
