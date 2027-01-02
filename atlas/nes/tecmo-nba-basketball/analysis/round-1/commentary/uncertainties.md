# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass-001 observations

The code uses physical pairs [2n, 2n+1, 14, 15] in the MMC3 PRG slots. A fixed routine may change the lower pair. Callback names follow the explicit selection, not the apparent address alone. Service seven as a PRG selector leaves the current mapping alone. The classification and trace limits in analysis/d1/evidence.md still apply. Instruction names describe mechanics even where an action, timer, display column or statistic has no confirmed game-facing name.

The chapter boundaries of several presentation streams and the extent of individual patterns remain uncertain. References and byte checks distinguish the court pointer tail, the injury string and duration tables, the five-byte formation commands in pair four, and several counted sprite and text records within broader spans. No inferred internal table boundary was promoted into the map. The opening DMC tail resembles the adjacent sample but its playback is unconfirmed. CHR notes describe storage and selection only.

### Questions for redirect

Follow evidence-policy.md and the physical gap list in analysis/progress.md. No structural proposal is attached. The following checks could discriminate alternatives without requiring a natural game route.

* At file $d879..$d87a in pair three [6,7,14,15], the candidate indirect read before GetScoreName would need a suitable pointer and Y. The explicit callers in DrawScheduleBlock pass a team ID in A directly to the shift, while GamePointer is reused for schedule addressing. Check whether any other contract consumes the preceding load or whether a data reference spans it. See source/game.asm:11147.
* Compare indexed ranges at the prompt rows, recovery frames, ball dispatch, opening targets and camera thresholds with the adjoining $60 gaps. The known dispatch starts at the low plane, and the first two opening pairs consume four bytes per group. These reads alone do not settle the neighboring byte. See source/game.asm:7468, 21271, 21724, 26384 and 35429.
* For the other isolated returns test tail-call boundaries, parallel paths and separate entry contracts. In particular the timed introduction's cancellation removes a return address at SkipAnnouncement, whereas the preceding reveal path is a tail jump. A return-shaped byte between the routines does not prove either a reachable exit or filler. See source/game.asm:7965, 18035, 28250, 29984 and 37593.

Two mechanical oddities deserve care in a future port. A zero literal count wraps Y after 256 copies, leaving the source cursor at the first literal. The diagonal teammate ranking path shifts low before high on the smaller error. The comments preserve both operations. Ordinary gameplay use of those edge cases is unconfirmed.
