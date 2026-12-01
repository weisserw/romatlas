# Round 5 commentary handoff

Status: **complete** for current-source readability on checkpoint pass-005 (== pass-004). The editorial audit was
not run; it is reserved for final acceptance. Classification is separate: the ROM stays incomplete (1 unknown byte,
bank 2 $8E6E, physical 20094; L-R2-001 blocked, L-RD4-001 rejected).

## Scope and method
- maps/current.json, analysis/state.json and the frozen commentary/phase1-state.json all have sha256
  5a370167afac5766c7530f4d66f7ce9c8d46a78bde978b36904a794bbc0d63b9. The baseline is unchanged, so the existing
  round-4 commentary was resumed in place; no preservation under analysis/round-4/ or fresh prepare was needed.
- All review credit carried: 1349/1349 scaffold entries reviewed, 855 units (1186 round 1, 59 round 2, 98 round 3,
  5 round 4, 1 round 5).
- Scope check over source/game.asm: no address-only auto labels, no raw-address jsr/jmp/branch operands, no TODO
  markers. All classified source (16 PRG banks, header, vectors, CHR) still meets the standard; no rewrite.

## What changed
- Bank 2 $8E6E note (commentary/annotations/b02.txt, rebuilt into source/game.asm): records why the byte stays unknown
  after round-5 review. In the ROM's four other RTS-RTS pairs a branch targets the second RTS. Here BNE $8E5F and
  the fall-through both end at the first RTS ($8E6D), so the idiom does not apply. Code versus leftover non-code
  byte stays ambiguous (evidence-policy.md:77).
- commentary/uncertainties.md: L-R2-001 marked blocked; "Round 5 changes" section lists the reopen conditions
  (observed fetch at physical 20094, a real consumer, or control-flow structure).
- commentary/tools/review.py: ROUND5_TOUCHED marks the $8E6E entry review_round 5; review.json regenerated (source
  line references shifted by the two extra note lines).
- The rebuild changed only the note lines in source/game.asm.

## Verification and reading copy
- Fresh `commentary.py verify`: byte_identical=true, source sha256
  688f959cba341e27a293e5013e9bea90a419cf63e8d7cef63b02603654eb1aa2 (commentary/verification.json).
- Reading copy refreshed: commentary/reading-after.asm.
- input/game.nes, maps/ and the toolkit were not modified.

## Unresolved meanings
Unchanged from round 4 (commentary/uncertainties.md): boss movement script meanings, unused StateTable entry-17
words, SndCmd_Halt purpose, static-only routines without callers (L-C2-001), RAM $D0, PaletteFlashTables+48,
small generic data owners, natural reachability of the round-3 brake (L-R2-002), and the $8E6E byte.

## Remaining gaps
- None in current-source readability.
- Classification: bank 2 $8E6E (1 B) unknown, explained in source.

## Next
No open commentary leads. Final editorial audit / archive acceptance is the natural next step.
Toolkit: no new issues.
