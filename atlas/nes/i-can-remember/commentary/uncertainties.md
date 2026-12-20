# Commentary uncertainties

## Pass 001

- Physical $360F, CPU $B5FF with fixed PRG [0,1,2,3]. See [SelectChr through RestoreBank](source/game.asm#L1925). The indexed values cover exactly the four CHR banks. The helper returns before that table and the shadow restore begins after the isolated byte. Neither establishes a role for it. Check whether the adjacent cartridge routines share an independently supported entry convention that would distinguish a null operation from a literal. Pass 1 already checked direct flow and pointer bytes.
- Serial helpers describe write sequences only. Their arrangement suggests reusable mapper code, but actual callers and behavior on another board are unknown. The pulse and hexadecimal output entries also lack confirmed use.
- Voice names describe streams and hardware writes. No score transcription or identification of every sound is implied. Computer and tie behavior follow the comparison and mode flags statically. Input experiments did not test every multiplayer mode or the completion stack shortcut on every route.

## Editorial disposition after redirect

The [selector and entry review](../analysis/redirect/r1-bank/review.md) resolves the earlier question as far as current evidence allows. The 27 screen descriptors and literal bank requests stay within 0 through 3. Neither the shadow helpers nor the serial sequences supply a null-entry convention. The interrupt vectors and completion stack shortcut have independent destinations. Pass 001 left file $360F unclassified. Its low two bits would duplicate an existing choice and no terminator is needed.

The [additional route](../analysis/redirect/r1-bank/handoff.md) reached a 16-card computer board after a name-entry edit. The snapshots show bank zero on that board, three after exit and one on replay. Together the runs cover every selector. They confirm computer movement, exit and replay, while the level thresholds and tie handling still rely on code inspection.

## Pass 002

[BankBoundary](source/game.asm#L1944) marks the one byte of user-authorized Manual Data at physical $360F. This local name identifies the boundary only. The [exception](../analysis/pass2.md) carries zero confidence and supplies no new evidence for either a literal or a standalone RTS. The prior limits on interpretation still apply.
