# Round 1 redirect handoff

Status: **complete**. Attempt analysis/redirect/r1-a/ was resumed from the first worker's saved frontier.
The first worker had run the traced route and built the ledger, but was interrupted before writing notes.
I did not replay any experiment and did not create a new baseline. Method, findings and frontier:
analysis/redirect/r1-a/README.md.

## Scope and checkpoint
- Input: pass-001c (maps/pass-001c.json = maps/current.json = analysis/state.json, sha256 8136d16b...).
  The ROM is 63.49% classified (166,440 / 262,160 bytes); 95,720 bytes are unknown in 172 ranges, all PRG.
- Redirect changed research and lead records only. The map, state, source, ROM and binary are untouched,
  so verification of pass-001c is unchanged (analysis/pass-001c-verification.json: byte_identical true).
- **Proposed bytes are not accepted bytes.** The leads below propose about 87,870 of the 95,720 unknown
  bytes. Disassembly must review them independently.

## Gameplay progression (artificial RAM-patched starts; the game then made the transitions itself)
The first worker's traced route (r1-a/tools/route_traced.sh, log at r1-a/evidence/route_traced.log) reached
these screens:
- qualifying result (state 4)
- race result (14) -> podium (5) -> drivers' championship (9) -> constructors' championship (17) -> next round (19/20 -> 2)
- final-round **season ending** (18) -> 15 -> title (6) -> attract demo race (11)
- retired (22), not qualified (24), practice lap times (13) and the pit stop screen (7)

The trace ran 34.6M instructions with 0 aggregate drops. Observed fetches are in
r1-a/evidence/r1a-observed.json.gz. Patch recipes are in analysis/scenarios.json (R1A-A to R1A-G) and
analysis/gameplay.md, and the frames are in r1-a/frames/.

## Findings and leads (analysis/leads.json; per-range byte lists in r1-a/evidence/r1a-proposals.json)
None of the generic-data groups below conflicts with any other evidence. In every group:
- no byte was fetched as an opcode, in either the round-1 or the r1-a observations;
- no classified code jumps, calls or branches into the range;
- no classified code region falls through into the range;
- no byte overlaps static code found by the extension.

The tools that produced these checks are in r1-a/tools.

| Lead | Status | Proposal | Bytes |
|---|---|---|---|
| L-010 (new) | ready | Code for the observed menu/result/ending handlers (states 4,5,7,9,11,13,14,17-20,22,24), extended statically; contexts [4,5,14,15] / [6,7,14,15]. Instruction list: r1a-extend.json | 2,568 (+~1,003 adjacent handler data/text) |
| L-004 | ready (updated) | Exact pointer-table bounds: $C20F (25 words), $C4D9 (25 words), $C50B (25 bank bytes + 3 trailing), $810D/$8113, bank 3 $AD84 (104 words) and $AE54 (36 words), plus the RTS at $AE9C | 421 |
| L-012 (new) | ready | $FC88-$FE2C: engine parameter table, dispatcher at $FCC0, an 8-word jump table, APU register writers and bank-6 sound trampolines | 421 |
| L-001 | ready (strengthened) | Banks 8/9 (file 0x100a5-0x1400a) as generic data. They hold an image of an older fixed-bank build linked for $C000 and up (129 of 138 aligned JSR/JMP operands are exactly +1). Banks 8/9 can only map at $8000-$BFFF and are never selected or observed. | 16,229 |
| L-011 (new) | ready | 16 smooth table ranges. $AC1F-$AD62 is exactly four 81-byte TracksideAnimStep tables. | 25,741 |
| L-013 (new) | ready | Seven bank tails filled with even-bit noise ((b&$55)==0 fraction 0.66-0.73, against 0.15 for code) | 17,341 |
| L-014 (new) | ready | 43 data ranges read by known code: sound data, metasprite records ($D454), race tables, screen tables | 17,303 |
| L-015 (new) | ready | Tile-map stream in bank 2 and the lower half of bank 3, between the already classified $53/$55 runs | 7,846 |
| L-005 | ready (refined) | What remains is about 5.9 KiB in banks 4-7 that no instruction reads with an absolute address. After L-010 is classified, trace pointer setups into it. | (residual) |
| L-006 | superseded | Split into L-011, L-013 and L-014 | - |
| L-002, L-007 | verified | Race end, standings, ending and practice were all visited | - |
| L-003, L-008, L-009 | unchanged | See the deferred work below | - |

Leads consumed: L-002 and L-007. Leads updated: L-001, L-004, L-005 and L-006. Leads produced: L-010 to L-015.

## Unresolved questions / residual (7,850 bytes, listed in r1-a/evidence/r1a-residual-after-proposals.json)
- **L-005, 5,919 bytes:** ranges in screen banks 4-7 that no instruction reads with an absolute address.
  Some of them show the noise metric above 0.5 (bank 6 $917B-$94B8 and $9A25-$9CEB).
- **L-010, 1,003 bytes:** data next to the handlers. Examples are the text $BC88 "PRACTICE LAP TIMES",
  the $FE/$02 table at $A705-$A80C, and the PPU-address/record tables at $8306-$8527 in bank 6.
- **815 unassigned bytes**, including bank 12 $8095-$80FF and the code-like fragment $AB56-$AB60.
- **L-009, 113 bytes:** the zero-page code image. It needs toolkit support (TK-005).
- No caller of $FCC0 or $FDBD was found. Their structure rests on the dispatcher contract, but reachability
  is unresolved.

## Deferred work (with reasons)
- **L-003 restart-code entry.** Its decoder is already classified code and its character tables fall under
  L-014, so it does not decide any unknown bytes. This is low priority.
- **Manual transmissions.** Only the driving code is involved, and that is already classified, so no
  unknown structure depends on it.
- **L-005 pointer tracing.** This needs the L-010 handler code to be classified first, because the
  pointer setups live there. Two setups were found already: bank 4 $9BE5 -> $9CBF and bank 5 $A071 -> $A10C.
- **L-008 static-code spot review.** Unchanged and still ready. It is a review task rather than research.

No rejection review is needed, because this is not a terminal handoff.

## Toolkit
No new toolkit issues found (analysis/toolkit-issues.md is unchanged: TK-001 to TK-005).

## Recommendation
**next: disassembly (ready leads L-010, L-004, L-012, L-001, L-011, L-013, L-014, L-015; also L-005
residual recipe, L-008, L-009)**
