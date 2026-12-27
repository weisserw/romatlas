# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass-001

The only structural questions remain the single bytes at physical $2D1E and $4DA9 in fixed PRG [0,1,2,3]. See [AfterFrameWaits](source/game.asm#L4174) and [BeforeHelpBranch](source/game.asm#L5196). Neither preceding exit falls through. No direct call or adjacent little-endian pointer was found in [the first pass](../analysis/progress.md). The reviewed menu and script vectors, installed frame handlers and reset redirect provide no additional entry. Check any remaining computed returns or split-address stores for an actual transfer to either byte. An isolated return opcode alone also fits inert data. Preserve both unknowns pending independent evidence.

The score initialization reads past the default numeric fields into the following prompt before overwriting overlapping name storage. This does not move the prompt boundary. ScreenRecordTail, byte zero of the piece records, the order stream boundaries within individual songs, and the use of blank CHR slots remain unclear. Some alternative routines and menu actions have only static support. No new gameplay reachability is implied.

## Final editorial disposition

The [redirect review](../analysis/redirect/r1-control/review.md) completed the proposed computed-return and split-vector checks, including stack balance and selector bounds. No independent entry contract or inert-byte convention separates the alternatives. Both isolated bytes remain unknown. Reopen only on new discriminating evidence.
