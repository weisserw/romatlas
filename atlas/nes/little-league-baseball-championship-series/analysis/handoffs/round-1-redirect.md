# Round 1 redirect handoff (attempt r1-a)

Input: checkpoint r1-disassembly (262160 / 262160 bytes classified, map sha256 b6286e65...), round-1 commentary. Unknown bytes: 0, so the residual ledger is empty.
Output: research and lead records only. ROM, map, state and commentary source were not edited.
Details: analysis/redirect/r1-a/findings.md. Commentary text to apply: analysis/redirect/r1-a/corrections.txt.

## Leads
- Closed: L-001 (callers), L-002 (table readers), L-003 (rosters).
- Ready: L-004 (47 commentary corrections), L-005 (three original bugs to document). Both concern text and names. No map correction is proposed.

## Rejection review
**A. "One of the 20 caller-less routines is really data, or a listed table is really code."**
Decisive evidence: raw search of all operand, branch, word and word-minus-one references, every hit viewed. Rules out: a stored pointer or direct call in the ROM. Does not rule out a target
computed at run time. Independent constraints together: complete decode between neighbours, valid targets and RAM names, meaningful effects (label sprites, player change animation), RTS/JMP
ends. Strongest competing reading: abandoned code against data that happens to decode; the coherent use of live helpers favours code. Outcome: classes stand; 7:$D65F is
positively unreachable. No useful next test: tracing cannot prove absence, and no computed jump exists besides InlineJumpTable.

**B. "Main state 28 is entered somewhere in ordinary play."**
Decisive evidence: enumeration of the writers of $047B; 29 only as a marker. Rules out: direct writes and INC/DEC chains. Not scripted: indexed stores with out-of-range indices; their
masks and loop limits were read one by one. Strongest competing reading: a wild write; nothing supports one. Outcome: unreachable by normal code.

**C. "The scene is garbled only because an earlier screen should have prepared it."**
Decisive evidence: same result from three snapshots, and no metatile set and CHR bank pair draws the layout continuously, while every layout in use finds its own pair. Rules out: missing setup within
the shipped graphics. Strongest competing reading: a mix of two CHR banks in one window; the screen has one 4 KiB background bank and the split records show no second bank for it.
Outcome: leftover from older graphics. The exact original picture cannot be recovered from this ROM.

**D. "The clutch and runner bugs are misreadings."**
Decisive evidence: natural freeze with a one-byte control for the runner; four of twelve trials at half speed for the pitcher (artificial). Remaining limit: the pitcher case has not been seen
in natural play, though 14 pitchers carry the rating.

## Open, with reason
- Why extra-inning simulations are replayed; what byte 14 and pitching byte 7 were for; the last scene's intended place. No reader or text in the ROM answers these.
- 100-run ending, squeeze, shift display, a championship against the computer played by hand: not tried; same code paths as visited ones or long play, no question depends on them.
- Song and picture data comments were not audited.

## Next round
Justified, for commentary only: apply L-004 and L-005, then a targeted recheck of one-line summaries that state carry results, table column order or per-side meaning, where most errors were found.
Another disassembly or redirect round has no concrete question at present.
