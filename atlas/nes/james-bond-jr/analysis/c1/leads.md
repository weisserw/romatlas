# Round 1 commentary questions

[Pass-001b](../../maps/pass-001b.json), [unknowns](../d1/unknown.json), [assembly](../../commentary/source/game.asm). Physical intervals half open. No mapping changes. Use [2,3,14,15] assuming the pair installed by ServiceGameplay before UpdateActors. Trace $C6A3 through the directory and actor handlers and confirm no intervening writes to PRG. Re-evaluate direct edges from handlers first added by the extended pass, independent of natural type selection.

* Bank 2 $9023/$9093 JSR $BC18. File $7C28..7C2C currently **data**, but BMI and BPL partition the sign and land on the two movement paths in MoveFacing. Test both joins and flag contract from $5F3 before accepting data here.
* Bank 2 $959A/$95DB/$9850 JMP $BADF, file $7AEF..7B80. A/Y are parameters, X indexes actor. Follow both allocation failure and coordinate setup into later shot helpers.
* $8EED/$9083 JSR $B94B inside $7916..7971. Split off the entry from its possible prefix. $9407/$9C64/$9C95 JSR $BDD7 and $979A/$97AE JSR $BDB8 within $7DC8..7E1F. Compare axis checks and carry use at each caller.
* $9FBC JMP $A830 at $6840..68AF. Trace timer and second-stage projectile setup. Seek additional indirect candidates through $41/$8C tables beyond the first directory pass.
* BIT aliases such as $BBFD or fixed $FAAF already overlap classified code and should not be counted as gains.
