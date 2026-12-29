# Redirect round 1

Input: checkpoint pass-001 (40,975 / 40,976 classified) and commentary/source. Nothing here changes state, maps or source.
Runtime recipes: `checks.py` (from the workspace: `python3 analysis/redirect/round-1/checks.py scratch PART...`).
Unknown ledger: one range, $92C5 (file 4821), fixed NROM context prg_banks [0,1,2,3], between code $925D-$92C4 and $92C6.

## L1: $92C5 = $60
**Decision: propose Code, one RTS, Static, reachability unproven.** This is an inference for disassembly to accept or
reject, not an observation. Before this round the case was only value, position and no reference, which evidence-policy.md
calls insufficient. What was added:

| Constraint | Finding | What it excludes |
|---|---|---|
| Exact bounds | $92C2 `JMP $92B2` ends at $92C4; $92C6 is entered by JMP from $99E6, $99EE, $9BB1. Both sides are code, so the gap is one byte. | Table tail, table head, part of a longer instruction |
| Reads | No operand or word in PRG names $92C5. The only indexed bases within 255 below it are $921D/$921E (X masked to $3E, end $925C) and $9205 (Y at most $17). All writers of the pointer high bytes $6E, $74, $78, $90, $92, $9C, $9E were listed: none loads $91 or $92 as an immediate, and no pointer-table entry falls in $91C6-$92C5. The random routine reads $8050-$814F only. | A constant with a reader |
| Fill | Both proven fills are $FF, and $92C6 is not aligned. | Padding |
| Stack | $925D is entered by JSR (at $9942 only) and the program has no PHA/PLA/PHP/PLP/TXS/TSX, so RTS is valid here. The next routine is entered by JMP from handlers that hold no return address, so the byte fits the end of $925D, not the start of $92C6. | RTS belonging to the next routine |
| Habit | Stale code after an added JMP occurs elsewhere. $8BD7 `LDA $0732` / `JMP $87F8` is followed by $8BDD `AND #$FE / ORA #$01 / STA $0732 / JMP $8067`, which uses the A just loaded: a routine's old ending kept behind a new jump. $AEE9-$AEF2 repeats $AEDF-$AEE8 byte for byte after its JMP. In all, six unreferenced entries ($82FC, $89D2, $8BDD, $8BEE, $8C54, $AEE9) sit behind a JMP or RTS between code bodies, and all six are code. | Lowers the odds of a stray constant |
| Value | $60 is 19 of 20,690 Data bytes (0.09%). A one-byte leftover instruction that ends a JSR routine would normally be $60. | Weakens a chance constant |

The remaining rival is an unread one-byte constant. Nothing supports it: the smallest data object is two bytes.
Generic data is not a fallback here, because the byte is not visibly non-instruction. If the proposal is rejected it stays unknown.

**Strongest counter-argument.** The other leftovers prove themselves with several instructions and known variables; a lone byte
cannot. No other one of the 242 JMPs has an orphan RTS after it: the ten JMP/RTS pairs all have a branch to the RTS. "No reader"
and "never executed" are symmetric, so exclusion alone does not favour code. The habit and value rows are statistical.
A reviewer who reads the policy sentence as covering this combination should leave the byte unknown.

Tried and refuted while attacking the claim: a hidden table extent, a computed pointer, a fall-in from $92C2, use by $92C6.
Runtime, 8 race frames: no opcode fetch, operand fetch, read or write of file offset 4821. That is a small sample and
supports the static result only. No useful further experiment is known.

### Rejection review (needed if L1 is rejected)
- Claim: $92C5 is an RTS instruction. The earlier rejection showed only that an unreferenced opcode is not enough; it did not
  show that the byte is data. The constraints above were weighed together this round.
- Strongest rival: an unread constant. Remaining gap: no positive evidence tied to this byte beyond value, bounds and stack fit.
- Nothing new in the ROM or at runtime could separate the two, so a rejection would be terminal at 40,975 bytes.

## Earlier acceptances: no corrections to classification
- $82FC, $831B: use $95/$0738, call $833B and the sound player, and join $AF79. $0738 has no other user.
- $89D2, $8A0E, $8A33, $8A4F: four selector arms, each copying 8 runs (2+6, 3+5, 8, 4+4) with X carried on; base-60 carry and borrow.
- $8BDD: continues from A = $0732 (above). $8BEE: loads Y/X exactly as $8BE7 does and falls into $8BF2.
- $8C54: indexes FinishPoseA with the $3E mask used by the live reader, then enters the sprite emitter with A=0, Y=0.
- $AEE9: exact ten-byte copy of live code.
- $A9E9: three words equal to the starts of three records already proven by their own reader ($A9EF, $A9FC, $AA07), directly after
  the double-zero end of the previous text. The same pointers-then-strings layout is used at $8849 and $B338. Independent endpoints, so
  this is more than a plausible pointer sequence; it would be generic data even without the table role.
- Copyright texts and the two $FF fills: visibly non-code with exact bounds.

## Small checks
- **Scroll split** (33 frames, courses 1 and 15, unpatched after course select): the slot loop starts near visible line -8 and the
  scroll call comes at line 44.0 to 52.8, in the plain sky between HUD and mountains. Cycles per slot: empty 929 (977-980 when a passed
  object is first removed at $9ADF), course object 600-791, player 685-772, rival 799-1161. So the balance is loose: the delay is longer than
  a course object and shorter than a busy rival, and the empty sky absorbs about nine lines of drift. Lines are computed from the
  NMI at scanline 241 and are good to about one line.
- **Snowplough**: Down from speed 85 on course 1 cut the speed to 37 in 64 frames with sound effect 6 and spray; releasing everything
  instead gave 86. No patch.
- **B jumps** like A: state 9/10, height peak -28. No patch.
- **Player 2 name entry**: visited (`p2-name-entry.png`). Pad 1 does not move the cursor, pad 2 does. Initials BCD were stored with owner $81.
- **Natural title wait**: the demo starts by itself about 1,230 frames after power-on; that run used Steep Peak run 2.
- **RandomMix**: static search finds one writer ($8D32) and no reader; 8 traced frames show 8 writes and 0 reads. RandomByte, as control, shows both.
- **$0770/$0771**: only the header copy writes them; readers of $0760/$0761/$076E/$076F cannot reach them with X = 0, 4, 8 or 12.
- **Sound 9**: every call to the two effect starters loads an immediate number, and none is 9.
- **Tree, snowman, mogul pairs**: same handler and same clearance height within each pair, and collision only tests type < 4.
  The only bit-0 use of a slot type found is $9A7B, which turns sleds around.

## Not pursued
- Courses 23 and 24 as the only record: same static bound as course 22 (S18).
- Courses 2-24 without patches: slow, and distance patches reach the same transitions.
- Original purpose of unused code, and song names by ear: no evidence in the ROM.
