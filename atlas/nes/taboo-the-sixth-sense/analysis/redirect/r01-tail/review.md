# Round 1 redirect • r01-tail

[Plan](plan.md) → [bounded audit](audit.py), [results](audit.txt).
[State](../../state.json) and [pass-001](../../../maps/pass-001.json) SHA-256
0be1da8c0a7804ce6882426f8fc96c037ee3ccdf727e8be7d63716d5e55d7296.
[Reading copy](../../../commentary/source/game.asm) SHA-256
5e8802f8b06087e4d5c683b48b83d87efe1309788a705fa8a1cbdbfc83174b28.
All source lines below refer to this copy. Static reasoning only. No changes to
the map, execution claims, or classification. Proposed 0, accepted 0 new bytes.

## Exact complement and rejection review

Internal map sorted by offset, header through end of CHR. Two half-open gaps,
each one byte, both $60. MMC1 effective PRG [0,1,2,3], CPU = physical + $7FF0
in PRG. Reset selects linear PRG, control and program calls only at lines 489
and 492. Later CHR changes do not supply alternate PRG aliases (8816–8865).

* **[0x24AB,0x24AC), PRG 1 $A49B**, region IDs 177/178. A trailing return
  after DrawNarrowOne is plausible. But the narrow path transfers directly
  back to FinishDateDigit via $A498 and the join already returns after updating
  the pen delay (5663–5702). The date-mode jump at $A148 enters $A49C
  (5088–5092, 5714–5723). Of 159 absolute jumps, the four other JMP/60
  pairs each have a branch into the RTS (audit lines 17–26). This supports
  shared exits in those examples, not a repeated convention of adding an
  extra RTS after a complete exit. The sole indexed absolute candidate
  $A3C1 reads $A3F8,X for months 1 through 12 decremented once (5520–5569),
  excluding X=$A3. No independent table, aligner or repeated fill predicts
  the byte. An orphan return and an isolated literal or spacer still fit.
  Bounds clear, role unresolved.
* **[0x51B9,0x51BA), PRG 2 $D1A9**, region IDs 263/264. Test a final
  sprite field, trailer or stationary return. [Parser output](audit.txt)
  compares each descriptor with the next in **physical** order. The first
  25 end exactly at their own FF before the next descriptor. ID 21 at
  $D0F7 has stationary motion, both defaults zero, 40 full four-byte records
  from $D108 and FF at $D1A8. Even clipping advances four here (7940–8003,
  8146–8250). Only ID 12 bounces and it too has full-width entries. All
  stationary lists parse without clipping at initialized drop zero.
  Thus $D1A9 is outside the sprite grammar. $C795 calls $D1AA directly,
  and the rank lookup builds a pointer forward to RankGroups (7928,
  8283–8323). The two PRG word matches $9BB0/$9D82 are LDA #$D1 in writes
  of PPU address $23D1 (4337,4550). The independent return control $C809
  has a motion vector and a JSR-backed update contract. The stationary
  descriptor here selects that very vector, not a second local return.
  A one-off trailer or alignment byte before an even code address remains
  possible, as does an isolated RTS. Code follows other records at both
  odd and even addresses without a consistent $60 suffix (audit lines 28–63).
  No clear non-code pattern covers this singleton.

Both next entries happen to be even, but the leading boundaries differ
(jump versus art terminator), and other odd starts immediately after tables
include $8399, $9DD1 and $A0C9. There is no independent evidence that either
particular routine needs alignment. Uniform FF padding before $FF00 gives
no reason to infer a single $60 elsewhere. Lack of use cannot decide data.

## Dispatch and remaining alternatives

5,673 decoded instructions in all 11,916 code bytes. No direct successor
outside code. Every indirect JMP reads a freshly composed vector or the
scheduled NMI vector. Each table uses doubled A, so even testing **all**
128 possible byte offsets per base yields neither candidate. No assumption
on score validity or normal selectors is needed for this exclusion.

- $8082 reads $0103/4 after TXS (531–552). ScheduleState at $FDD7 stores
  both bytes from $FDF2,X and idles (8730–8742). The deferred form state
  is cleared at 4612, set to SexFrame at 5584 and tested at 4721.
- $97A8 dispatches from $97AB based on score or effect bytes (3620,
  3766, 3863–3872). Additional audio requests or selectors cannot change
  the base or doubled stride.
- $C7FE/$C91E use $C801/$C805 with header byte 3 (7949, 7996, 8243).
  $C807 supplies $C809, the only classified RTS without a direct
  predecessor. No split vector mechanism found. Neither target-minus-one
  word appears in PRG. PHA/PLA at 7227–7286 and 8671–8677 save position
  and bit count, with no synthetic RTS transfer. TXS is reset/NMI setup.
- CHR copy (1520–1542) reads PPU data into RAM from $0200. Its extra
  page cannot establish either PRG role. The optional sprite loop and
  sound setters are included in the control sweep. No remaining supported
  mechanism points to either location. Forcing PC or RAM vector would
  only test the already known behavior of RTS.
- [Checklist](../../scenarios.json) covers title, forms, shuffle, dealing,
  reading, Final Outcome, number options, results and return. Intermediate
  spread positions use the same handlers and art directory. Results exit
  to title (1880–1882), and no additional level, boss or credits route
  appears in the frame state list (378–400, 8747 onward). No unvisited
  distinct later milestone with a supported shortcut identified.

No ready leads. Reopen for independent evidence of an entry, a specific
producer of a resource encompassing the byte or a demonstrable structural
convention. These are absent here. Additional gameplay permutations have
no identified discriminating test. Incomplete pending coordinator review.
