# Round 3 - redirect handoff (attempt r03)

Input checkpoint: pass-003 (maps/current.json = analysis/state.json, map sha256 82d75c37...), commentary round 3 complete.
Research only: no map, state, source or ROM change. Evidence: analysis/redirect/r03/.
Classification unchanged: 262157/262160 classified; unknown = 0x001EA (b0 $81DA), 0x184DC (b6 $84CC), 0x1EF1D (b7 $EF0D),
each a lone $60 directly after a terminal instruction (rts / unreachable rts / jmp) and before established code.

## Avenues (prior r02 work reused, not repeated)
r02 already covered: branch encodings (any region kind, +-130 B), absolute and word-1 (RTS-trick) hits over all PRG,
labelled split lo/hi table pairs, indexed-load consumers, observed fetches, exact 10-byte copy search, fill/alignment and the
post-terminal-rts convention scan (analysis/redirect/r02/residual-refs.json, convention.json, residual-review.md).
New in r03 (analysis/redirect/r03/avenues.py -> avenues.json, 20,561 decoded classified instructions):
- A. Immediate hi/lo pairs (lda #hi .. lda #lo within +-16 instructions; covers pha/pha/rts pushes and immediate vector set-up)
  for each target T and T-1: 0 hits for all three.
- B. Every indirect `jmp (vv)` (26 sites; vectors $22, $0C, $24, $FFFC) and its writers: $22 set only from immediates
  ($9D14/$A114/$A134/$A534); $24 from immediates/computed VRAM-style pointers and the bank-4 word table $BC24 (already in the
  r02 word scan); $0C (bank-6 sound) from EnvelopePhaseTable $8464 (3 entries $846A/$8492/$84A6, bounded by `cmp #$06`
  in RunEnvelopePhase) and data-pointer tables $879F/$8747/$8753 whose pairs are not $84CB/$84CC. None reaches a residual.
- C. jmp/jsr into RAM ($0000-$07FF, $6000-$7FFF): none, so no self-modifying/RAM-copied code exists to carry these bytes.
- D. Relocation-tolerant copy search (opcode+mode skeleton, operands ignored, 8 instructions before and after each byte):
  0 matches, so no deleted-source/edited-copy correspondence (the route that decided the bank-4 stubs in r02) exists.
Result: no new reference, consumer, copy or convention. The r02 rejection premises are unchanged and confirmed broader.

## Compact rejection review (3 lone $60 bytes)
- Claim needed: each byte is Code (an `rts` instruction) or Data, exact 1-byte bounds; bank context is not in doubt
  (b0/b6 switchable with known neighbours, b7 fixed).
- Decisive artifacts: r02/residual-refs.json (no refs of any kind), r02/convention.json (15/15 post-terminal rts in classified
  code are referenced @return targets; no unreferenced proven-code example), r03/avenues.json (A-D all empty).
- What they rule out: every supported entry mechanism (branch, abs/indirect jump, RTS-trick/pha push, table, RAM copy) and any
  copy correspondence. They do not prove data: $60 is also this ROM's blank tile value, so a stray data byte is possible.
- Independent constraints together: position (between terminal instruction and established code), value (one opcode), no
  consumer, no fill/alignment ($81DB/$84CD/$EF0E unaligned; fill is $FF/$00/stripes). These do not discriminate code from data;
  the only positive observation remains the byte value.
- Strongest competing interpretation: dead duplicate `rts` left by a source edit (consistent with the r02 bank-4 stub precedent)
  vs. a stray data/padding byte. evidence-policy.md: "An unreferenced return opcode ... lacks sufficient structure on its own".
- Why no further test: every remaining mechanism that could supply a second constraint has now been tested negative; a further
  test would need external evidence (original source/listing) that is unavailable. Keep unknown (3 B).

## Gameplay checklist review
- Unvisited: natural boss arenas. Attempted practical shortcut: derm/stage start of stage 6 (section 5), walk Right with an
  artificial pit bridge (clamp airborne player Y at the park floor $B0; health/timer keep-alive) -> boss type 49 spawned from the
  section's own end record (bank-4 list $8241, record `36 B0 31 00`, column 54) - first non-fabricated boss spawn (r01 used a
  fake record). Fight/section clear not completed: in the patched state the arena has no floor collision for the player (falls
  through at X $610-$6A0, lives lost); a speed-capped variant is too slow. Recorded as S-r03-boss49-pitbridge
  (visited-artificial); sections 7/11/15 not retried (same obstacle; boss code already classified, coverage only). Missing fact:
  the column collision-buffer contract after fast scrolling.
- Commentary correction found: PlayerState $033F=1 is the ordinary airborne/falling state (walking off a ledge sets it; landing
  clears it); death is falling below Y $100. The RAM note "1 = killed/death hop" is too narrow - fix in the next commentary pass.
- Other checklist items (mask trigger, 2P alternation RAM proof) unchanged: no new contract evidence; they are behavioural only.

## Leads
None added or reopened (leads.json pass entry r03 records the empty result).

## Recommendation
(c) terminal incomplete: 3 unknown bytes with the rejection review above; no ready lead and no credible revised test.
Optional editorial follow-up at final acceptance: correct the PlayerState $033F comment. No toolkit issues found
(analysis/toolkit-issues.md unchanged). Server stopped; scratch cleaned (disk ~1.9 GB free).
