# R2-A1: rejection review of the two unknown bytes

Input: pass-002. New evidence: `python3 idioms.py` (read-only), output idioms.txt; section letters below refer to it.
Reviewed: [R1-A1](../R1-A1-residual-rts/README.md) (proposal) and [investigation.md](../../investigation.md), "Round 2 / disassembly" (rejection).

**What changed since R1-A1.** The reference search was not repeated. The new question is whether sibling routines tie either byte to a routine. Stop condition: no such tie found.

**Result.** Both bytes stay unknown. No proposal and no further test on this ROM.

## New facts
1. **A return can belong to the routine after it.** 43 returns stand directly after another RTS or JMP. 31 are used only from before, 7 from both sides, 3 only from the routine that follows, and 2 are the residuals (C). The three are 5:9F61, 6:A2FB and 7:DF8D. So a leftover could have belonged to either neighbour.
2. **Both ways of ending a routine with a call exist.** 14 `JSR x / RTS` pairs were never shortened to `JMP x`; in 6 of them nothing else uses the RTS (A).
3. **No alignment.** Code after a routine end starts on even and odd addresses about equally often (G).
4. **Unread filler does occur between routines.** 7:C0F9 holds four $00 bytes with code on both sides.

## 5:8220 (file 82480)
| Step | Finding |
|---|---|
| Claim | One-byte code region, RTS. Reachability not claimed |
| Decisive evidence | `JMP $E3B8` ends at 821F and live AnimateWalker starts at 8221. No branch, call, pointer or operand names 8220 |
| What that rules out | Every known entry and every known reader. It does not rule out a leftover instruction or a stray byte |
| Edit history: `JSR $E3B8 / RTS` became `JMP $E3B8` | Possible: 39 other sites call $E3B8 with JSR (B). But the only other jump to it, 6:B238, left no RTS behind, and neither did any other JMP in the ROM |
| Edit history: early exit of a neighbour | Nothing requires it. TestWalkerPoint has no exit branch. AnimateWalker has its own return at 8236, used by the branch at 8229 |
| Strongest competing reading | A stray byte, never executed or read |
| Verdict | Insufficient. The constraints together give the exact bounds and a suitable place for an RTS, but no routine that needs or once used it |

## 7:EF6D (file 126845)
| Step | Finding |
|---|---|
| Claim | One-byte code region, RTS. Reachability not claimed |
| Decisive evidence | RTS at EF6C ends the clear routine; the uncalled entry EF6E follows and falls into live AddScore (EF72). No reference to EF6D |
| What that rules out | As above |
| Edit history: early exit of AddScore | The best candidate found. ScrollMap returns through a second RTS placed just before it (DF8D). AddScore could have done the same with `BNE $EF6D` at EF78, which is in range |
| Why that is not enough | AddScore now has `BEQ $EF7B / RTS` there. 25 places in the ROM jump over a single RTS this way (E), so this is a normal form and not a sign of an edit |
| Edit history: empty body of a removed routine | Would explain it too; no trace |
| Strongest competing reading | A stray byte. Filler exists in this bank (C0F9), though it is $00 |
| Verdict | Insufficient, though stronger than 5:8220. Two different histories fit and nothing chooses between them or confirms either |

## Generic data, for both
Not supported. The policy asks for a repeated pattern, a uniform run or visibly non-instruction content. One $60 between two routines is none of these; it is a valid instruction where returns are common. The absence of a reader does not make it data. The four single $00 bytes accepted as data in bank 3 are no precedent: they lie between data regions.

## Check of the reviewer's reasoning
- **Sound:** the 41 live examples are code because something branches to them, so they cannot vouch for an untargeted byte. The policy names this case: an unreferenced return opcode is insufficient on its own.
- **Too strong:** "The value of the byte again, not a further fact." The value is legitimate evidence. A random stray byte would rarely be $60, and both are. This makes RTS much the likeliest reading. It says nothing about which routine the byte belongs to, so the decision stands.
- **Too narrow:** "The ROM has no trace of such an edit." Unshortened `JSR / RTS` pairs exist, so the starting form is attested. The edit itself is not.

## Check of the proposer's reasoning
- "Banks 5-7 have no other one-byte data island" is true, but C0F9 shows that unread filler between routines exists.
- The counts of live examples were given more weight than they carry.

## What could reopen this
Another revision of the game in which the byte is used, missing or different. None is available here, and ROMs may not be downloaded. More counting or reference searching in this ROM would not help.
