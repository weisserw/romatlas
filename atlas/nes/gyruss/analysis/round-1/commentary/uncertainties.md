# Commentary uncertainties

## Twin missile lookup and possible barrier

In pass-001, the two bytes at physical $4873–$4874 (CPU $C863–$C864 in fixed slots 0,1,2,3) decode as a zero-page rotate. TurnTwinMissile reads those same bytes indexed by the side field and branches on the result after TAY. FireTwinTurret writes one then zero as it creates the two missiles. Both selected bytes ($26 and $28) are nonzero even indices into the paired velocity tables. The apparent rotate of the score threshold would therefore be skipped on these paths. Check all producers of this kind and writes to the side field, then rerun the control walk with the two bytes excluded from fallthrough and compare the resulting boundaries. The commentary retains the verified code view for this round.

## Other limits

No caller was found for ScanActiveKinds or SkipToNextChannel. Their neighboring tails explain their required entry conditions. The names of enemies and bosses describe motion and slot relationships. The two departure bytes set to three have no confirmed later reader. The exact divisions between individual music pieces, image streams and unreferenced trailer fields are unresolved. The directory readers, stream controls and indexed consumers support the documented formats without requiring a unique interpretation for every byte.

### Redirect check R1-TWIN

[FireTwinTurret](source/game.asm#L11091) allocates kind $3C. Check the corresponding ObjectStateDirectories entry at $AD34, the state list at $C83C and the [turn](source/game.asm#L11139). The indexed read at $C85D feeds TAY then BNE $C8A6. Look for direct, inline and state-vector entries at $C863 or $C864 and for alternative initializers of this kind. The two-byte candidate starts immediately after that branch and ends before the [independent timer state](source/game.asm#L11156). [ApplyMissileTurn](source/game.asm#L11221) uses offsets $26 and $28 in both signed word arrays, yielding angular velocities +384 and −384 in 8.8 units, both with zero radial velocity. A bounded rewalk excluding that fallthrough should preserve the timer state's independent entry. Check byte identity after any structural edit.
