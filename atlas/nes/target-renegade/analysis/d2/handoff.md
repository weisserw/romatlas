# Pass 002 independent review

[Input](../../maps/pass-001.json) · [redirect results](../redirect/r1-motion-colors/results.txt) · [static tests](check.py) · [application](apply.py) · [output](../../maps/pass-002.json) · [verification](../pass-002-verification.json)

Both claims verified as Static under MMC1 [0,1,14,15]. Offsets include the header. The [prior questions](../d1/evidence.md) were appropriate. The combined evidence below distinguishes the two shapes even though both immediately follow RTS. No assertion about actual entry, original source placement or dead code.

## R1-MOTION

PRG 0 file $176F–1771, CPU $975F–9761. The $1749 branch lands at the $176E return also reached after restoring X from $79. The type-eight word at $13CE plus the dispatch increment fixes the next entry at $9762. The intervening JMP transfers to the start of FastMotion. Its operand is independently constrained by both JSRs at $17B0 and $17BA in that next handler. With the RunActor convention the JMP preserves the actor index and the caller return. Facing supplies the sign, each arithmetic path sets carry locally and wrap temporaries balance before store or retirement, including the alternate BCS within BIT at file $14BB. ArcTravel transfers to the two direction-specific inner entries. StrikerRoute and CarrierRoute show the isolated JMP idiom even though only their own entries have dispatch evidence.

An arbitrary triple or table entry would need to encode both this transfer and a separately established shared target. At $279B, Y starts masked to 0 or 1 and can only change from zero to one or one to zero, bounding $9697,Y far below $975F. The split candidates in the redirect scan cross established actor words or audio storage. No direct or stacked entry word found. A surviving prior JMP still has the same structural role. Revisit for a conflicting data use or a supported incoming edge. Preserve FastMotionTail as a single instruction with reachability open.

## R1-COLORS

PRG 1 file $3AF4–3AF6, alias $BAE4–BAE6. Generic Data with lower confidence. The direct JSR at $1238 and stacked word at $1FE41 agree on $BAD9. The loop already writes $013F through $0100 and returns. The only two PRG occurrences of the final branch and RTS triple are contiguous here. The second ends exactly before the independently matched $3AF7–3FCF and $3BAF7–3BFCF intervals. At the preceding three CHR positions the contents differ. Other interrupted matches in the redirect scan support the plausibility of residual bytes at a graphics boundary. They do not prove any particular build process or graphics identity for this triple.

The local static interpreter checked both N values and every X from 0 through 64. The second BPL targets DEX, so N set or X zero returns without stores. Otherwise it writes A to X bytes beginning at $0100 in descending order. This conditional fill works mechanically. Its behavior follows directly from copying the previous branch displacement, without the independent target selection seen in R1-MOTION. Neither reset route uses an incoming color, count or sign. EnterService restores Y last, leaving the sign dependent on Y. The reference scan finds no alternate setup, applicable stacked/direct word, or analogous branch-return entry after RTS. The independent boundary, closed routine and exact tandem repeat favor a residual suffix over a second interface. No basis for a separate RTS or a table label. Reopen for evidence of an alternate caller supplying the conditional interface. Forcing the PC would merely exercise the assumed contract.

## Next phase

Update both former unknown comments in the reading copy and run the current-source review against pass-002. No changes made to commentary. Prior [routes](../scenarios.json) cover all seven levels and rescue with artificial late progression. No supported gameplay fork distinguishes either structural claim. No new execution. One existing nonblocking [toolkit limitation](../toolkit-issues.md), no new issue. At handoff 19 GiB free and prior scratch 472 KiB unchanged.
