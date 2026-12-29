# Commentary uncertainties — pass-003

The three $60 bytes below are Manual Data by user exception with zero
structural confidence. Their original roles remain unresolved.

All offsets include the header. PRG remains fixed at banks [0,1,2,3].
See the existing [leads](../analysis/leads.json) and [results](../analysis/r2/results.txt).

* R1-03 [file $14B9](source/game.asm#L3315) follows the shared venue return.
  The three local branches land on that prior return. An independent entry
  would distinguish a second return from incidental data.
* D2-01 [file $324C](source/game.asm#L7688) is one byte beyond paired
  32-entry pose arrays. The literal at CPU $A4B7 shows $60 can be used as
  a pose. StrideLookup contains indices through $1C, but [neutral motion](source/game.asm#L5157)
  can read beyond it. Jump standing reads $B9. [Tournament lane two](source/game.asm#L7627)
  alone consumes the index and uses generated motion. The [selector check](../analysis/redirect/r2-boundaries/review.md)
  found no supported path supplying $20 for the alternate group or $40 for
  the base group through both gates. A separate data field or independent
  return contract remains possible.
* R1-04 [file $3513](source/game.asm#L8118) cannot serve as a direct return
  for the saved-X path. A separate path with an ordinary return frame
  remains unestablished.

R1-01 and R1-02 have static contracts. No selection of either alternate
exit is established. The [prior semantic limits](../analysis/round-1/commentary/uncertainties.md)
on hurdle thresholds, mat layout, art, scripts and audio still apply.

[Even stance](source/game.asm#L5243) writes three to pad history or $0190 according to lane.
The purpose of this asymmetry remains unclear.
