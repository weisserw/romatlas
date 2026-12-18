# Round 2 rejection review

Checkpoint pass-002, 262160/262160 classified, 0 unknown. There are no unknown ranges to defend, so this reviews the accepted judgements instead. Checks: analysis/redirect/r2-a/review.py (log review.log), extents.py, extents2.py, bbfd.py, and the r1-a scripts named below.

## 1. Foreign residue as Data (7:FC61-FFBC; BFC2-BFD7 in banks 0-5; BFC4-BFD7 in bank 6)
- Claim: not code of this program; kind Data.
- Primary evidence: the bytes decode as 65C02 (PHY, PLY, STZ, INC A). Their own table reads fit a page at $4000-$5FFF, which is register space on the NES. No absolute operand of live code names 7:FC61-FFBC. The stale bank 7 filler before it ends at FC60.
- What this rules out: use as 6502 code at its place in this ROM. It does not rule out that the bytes are code of another machine; the map says so in its evidence.
- Competing reading: "Code", counting any CPU. That is a matter of convention, not of missing evidence.
- Limit: the BFC2/BFC4 tails have no table read, so their base address is inferred from shared idioms only. The map text says this.
- Immediate pairs can form addresses in this range (260 hits for all tails and the residue, in either byte order). They are grouped by value in review.log and were looked at as a list, not traced at each site; most are $FExx/$FFxx fills or signed speeds.
- Reopens it: a live pointer into the range with a traced use, or a rule that residue of other programs counts as Code.

## 2. Stale bank tails as Code/Data copies
- Claim: leftovers of earlier builds; code and data split as in the original; reachability not claimed.
- Primary evidence: 6915 of 6978 bytes align with live bank 6 and 542 of 542 with live bank 2 (r1-a/stale_align.py). No absolute operand of live code names a byte of its own bank's tail, apart from the mapper writes to $BFFF (review.py a).
- What this does not show: that no indirect pointer enters a tail. The map does not claim it.
- Found by this review: one copy was missed, 3:BBFE-BBFF. The earlier scan needed four equal bytes. See lead R2-L1.
- Reopens it: a live pointer or a bank state that executes a tail.

## 3. Routines without a located caller as Code
- Claim: complete routines, no located caller.
- Primary evidence: 25 entries listed by review.py b. 22 follow a return or jump. The other three (1:8513, 7:C72C, 7:DCEB) follow a data gap, which the script prints as fallthrough.
- Address words (entry, or entry minus one) were searched in the same bank and the fixed bank. All hits lie inside other instructions except one data hit for 7:F96A at 6:8429, inside the low-byte table of a level map. No pointer table names any of them.
- What this rules out: a direct call or a plain pointer table in the same or fixed bank. An indirect call by computed address stays possible; the wording "no located caller" allows for it.
- 3:9CB1 worked when forced. 7:DCEB decodes fully but cannot show its text with this ROM's graphics.
- Reopens it: a trace that fetches one of them in ordinary play (removes "no located caller"), or an instruction in one that cannot be valid.

## 4. "No located setter"
- sceneExitFlags bits 0, 4, 5 ($05): all direct and indexed stores that can reach $05 were listed (review.py c). They are the pad reader, UpdateInput, the memory clear loop and two places in bank 4 that set bit 1. Nothing sets the other bits. Sound as worded.
- Baragon state $4x: every store to objState in his routines and in HitBaragon was read; they give $0x-$3x, $5x, $6x and $FF, and the steps only count down the low digit. Sound.
- Limit: indirect stores through a pointer were not enumerated for either case.

## 5. "No located reader"
- 0:86E0, 1:81D0, 1:9D52, 3:9C24, 4:81BE: no operand or immediate pair of live code in the same or fixed bank lies in or just before the block. The hits listed are calls to the routines right behind them.
- 7:F0C8 (first 16 bytes of the story text): the only pairs forming $F0C8 and $F0D0 are attribute fills at 7:D9E5. Confirmed unread.
- Reopens it: an indexed read with a base further than three bytes before the block.

## 6. Static commentary claims
Seven were tested at run time. Two statements about the helper object were too broad (its bombs can cost the player life; it usually drops pairs). The rest held. This was a sample: other behaviour notes rest on reading only.

## Conclusion
No accepted kind is overturned, and nothing should return to Unknown. One small correction follows from a threshold that was too strict (R2-L1, two bytes Data to Code). Two comments claimed more than the code supports. With those applied, the open questions are about origin or intent and have no test left in this ROM.
