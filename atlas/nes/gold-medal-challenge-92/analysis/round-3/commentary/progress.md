# Round 3 commentary • pass-003

Preserved [all pass-002 commentary](../analysis/round-2/commentary/) before verified preparation. The frozen map and state now match the live files, SHA-256 9c0c0384de659498b5b2ebc16eca428f796e4259c0994094bbb177274b8d2b19. Compared physical ranges, views and evidence. Only three menu regions changed. Carried the remaining review and checked related dependencies in [source](source/game.asm).

ScriptChooseResultRow builds X and Y pointers in separate writes. The first draw uses column zero before input. The two text runs fit its four-block highlight. Named grid limits, shade cycles and script destinations, distinguished frame edge coordinates from confirmation positions and replaced numeric CHR slot destinations in task stores. The [inventory](review.json) covers 262,160 bytes in 3,420 ranges, including 2,203 code, 1,193 data, seven text, sixteen image and one explained unknown. Checked every region summary, code fragment coverage, unit bounds and label locations for 3,268 distinct units. All 17,850 instructions and 5,435 task commands retain review. No classified ranges deferred.

[Verification](verification.json) rebuilt byte-identically, SHA-256 fbc97509e900f52142360e421b0773bcab6eea423186e2528ac4540f97272acd. [Reading copy](reading-after.asm) refreshed. [Remaining questions](uncertainties.md) include the sole unknown at file $1FC6F. No new toolkit issues. Final editorial acceptance followed below.

## Final editorial acceptance · pass-003

[Editorial review](editorial-audit.md) completed with 353 revised names and eleven newly documented structures. Corrected button selectors, subtraction, rank ordering and clock arithmetic. Retained all scaffold ranges and prior valid coverage. No classified source deferred. Only file $1FC6F remains structurally unknown.

The [final audit](audit.json) passed 3,420 regions and 4,136 records for 3,279 distinct units. The refreshed [verification](verification.json) matched the input byte for byte and the [reading copy](reading-after.asm) reflects the accepted assembly. No new redirect lead or toolkit issue.
