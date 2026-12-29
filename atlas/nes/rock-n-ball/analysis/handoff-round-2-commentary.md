# Handoff: round 2 commentary

- Scope: fresh baseline from round-2-disassembly. Round 1 names, comments and review were carried over by physical range, then corrected. The map is unchanged.
- Checkpoint: generated/round-2-commentary (copy of commentary/source). Editable names: `analysis/commentary-names/`. Round 1 copies: `analysis/round-1/`.
- Verification: byte-identical, [report](round-2-commentary-verification.json). Input ROM hash unchanged. Reading copy refreshed.
- Audit: 1,382 regions and 1,425 units reviewed, editorial audit recorded, toolkit audit passes ([audit.json](../commentary/audit.json)).

## Changes
- All 14 corrections from [handoff-round-1-redirect.md](handoff-round-1-redirect.md) and the wording in [handoff-round-2-disassembly.md](handoff-round-2-disassembly.md) are in the source.
- Reading the code against its comments found further errors, now fixed:
  - Left raises the left flipper and A the right one. In pinball the lower pair is skipped while the upper half is on screen.
  - Steps per frame: seven in nine ball; nine in pinball, soccer and ice hockey; eight elsewhere.
  - Up at a soccer throw-in adds speed; it does not turn the angle.
  - The centre-line reroll of the CPU dice changes only the first die, or writes past the table when the ball rises.
  - Bomber's hatches face down (0) and up (1). Each opens against the other side.
  - Pickup value 3 pays 500, the least of the four.
  - In soccer and ice hockey, the CPU goalie branch labelled `swing_left` presses A and swings right. It is now `swing_right`.
- Title keywords, ball states, buttons and the mapper's mirroring register are symbolic in more places. Six operands that named the byte before a table now name the table minus one.
- [uncertainties.md](../commentary/uncertainties.md) is rewritten. Questions settled by play are gone.

## Readability
- Every data label has a role or format note. Of 644 global code labels, 85 have no comment: vectors, one-line stubs and sprite hiding.
- Coordinates, tile numbers, palette rows and most graphics bank numbers stay numeric.
- Weakest spots: sound streams are described by format and use, graphics banks by the screens that map them.
- This pass read code. It did no new gameplay tests.

## Remaining
- Open: 38 bytes in six places without a reader, two goalie size tables without a reader, and routines without a caller. No concrete lead for any of them.
- New questions for redirect: none.
