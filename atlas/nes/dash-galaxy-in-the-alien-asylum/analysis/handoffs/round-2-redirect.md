# Round 2 redirect handoff (attempt r2-a1)

Scope: redirect after round-2 commentary. Input checkpoint **pass-002** (maps/pass-002.json, sha256
c591e015...4030); map/state/source/ROM unchanged by this phase. ROM classification unchanged:
99.99% (65548/65552; 4 unknown: $964f, $9bf3-$9bf4, $e7c0). Research dir analysis/redirect/r2-a1/
(scripts + outputs; leads backup leads.before.json). Leads: analysis/leads.json pass "round-2 redirect r2-a1".

## Findings
- **L-014 sound block fully parsed** (sound_extent.py/.txt): using the commented driver grammar, 27
  entries x 4 track tables give 108 track streams ($8606-$8808), 27 phrase-offset tables ($8809-$88ee)
  and 115 phrases ($88ef-$90aa); instruments 0-26 used. 0 errors, 0 overlaps, exact tiling. Gaps only:
  $85f6-$8605 = two instrument-shaped records 27-28 (never selected) and $90ab (1 trailing $ff, no reader).
  Note nibbles used 0-12, so the 14-word SoundPeriodTable ends at $83ce without conflict. Preceding tables
  bounded by encoded consumer bases. Proposal: sound_split_proposal.json (15 Data/Static regions).
- **$e7c0 (L-015)**: new combined constraints - 3-byte (dy,dx,tile) piece format (L-011); X off-screen test
  branches to @skipPiece with Y at the X byte (needs 1 iny), so `iny` at $e7c0 + @skipPiece = exactly the
  skip from the Y byte; SprBaseYHi ($bd) is computed twice but never read (ybhi_refs.py), i.e. the Y-hi
  visibility test that would target $e7c0 was removed; $c8 is not a fill value here; no reference. Proposed
  Code/Static, reachability unresolved (cf. accepted L-003).
- 2-player mode does not exist: TitleWait offers only Start / level-select code / timeout; no $4017 read
  (scenarios.json S-013 updated: unavailable).
- BarTiles tail $d7ab-$d7b7 and DataTail_FFB5 are already classified Data; no reader found (word-ref scan
  hits at $a1e1.. are `lda abs` opcode/operand coincidences). Nothing to change.

## Ready leads (for disassembly pass-003)
- L-014: replace region phys 932 len 3352 with sound_split_proposal.json (0 bytes, labelled layout).
- L-015: $e7c0 Code/Static 1 byte (expected 65549/65552; 3 unknown left).

## Rejected / deferred avenues
- $964f (L-016, blocked) and $9bf3-$9bf4 (L-001, blocked): see review.
- L-006/L-007/L-009: semantic names only, all bytes classified; low value.
- $d7ab-$d7b7, $ffb5-$fff9 role: no consumer; bytes already classified; further search has no prospect.
- 2-player: unavailable (negative static evidence above).

## Rejection review (residual unknowns other than L-015)
| Candidate | Decisive evidence | Rules out | Constraints combined | Competing interpretation | Result |
| --- | --- | --- | --- | --- | --- |
| $964f rts after `jmp @oxygenBar` (DrawHudStatus bomb branch) | idiom_scan.py: not a branch/jmp/jsr target; r1 pointer scan negative; all 7 RTS after jmp in accepted code are branch targets (no dead-RTS precedent) | live entry, data consumer | no record format, no orphaned state (unlike $e7c0), no fill pattern | dead leftover `rts` vs filler | insufficient: bare unreferenced return (policy); stays unknown |
| $9bf3-$9bf4 two rts after QueueHexByte rts | same scans; HexDigitTiles index 0-15 from $9bf5; only word hit $b250 is a lo/hi table straddle (r1) | table head, consumer, entry | QueueHexByte itself has no caller (debug helper) - stub routines plausible but unreferenced | stripped debug stubs vs filler | insufficient; stays unknown |
Revised test considered: none discriminates; runtime execution cannot classify unreferenced bytes.

## Recommended next step
**another cycle**: disassembly applies L-014 split and L-015 (after independent review), commentary
re-keys the sound labels and $e7c0, then redirect. If L-015 is accepted, 3 bytes remain whose
rejection review above is expected to stand (likely terminal incomplete thereafter).
