# Pass 001 commentary

All 85 classified regions and the single unknown boundary reviewed in [game.asm](source/game.asm). [Inventory](review.json) contains 260 units spanning 65,552 bytes. Checked each unit location against its label. No readability ranges deferred. The editorial gate remains pending.

Named all 460 static control targets, RAM and hardware accesses, important commands, screen IDs, button masks and card flags. Traced voice arbitration, interrupt vector changes, sprite-zero splits, score conversion, ranking insertion, card generation, flip synchronization, opponent memory and completion stack unwinding. Split table views at consumer-supported fields while retaining the local binary references. [Limits and redirect question](uncertainties.md) include physical $360F.

Initial edit failed at physical 48 because relocatable data labels included the header. Giving PRG data its CPU origin fixed this. Reverified after constants and field corrections. [Final verification](verification.json) matches the original SHA-256 82ca3ebc310e4e969b454731597117805c90a98b01d316b7738b02ba693956e8. Refreshed [reading copy](reading-after.asm). No new toolkit findings.

## Final editorial acceptance after redirect

Both frozen references still match the live pass-001 map and state. Checked existing unit and region anchors and the redirect evidence. Clarified the four-byte score stride, selector limit and shadow write, gave the ranking name offset a separate alias, and distinguished working addresses used for decimal conversion, player text, tile writes and palette reads. No code or data anchor moved. [Updated findings](uncertainties.md) preserve the single unknown. [Final audit](audit.json) passed with 86 regions and 260 units, a fresh byte-identical rebuild and refreshed reading copy. The earlier pending status is superseded. Structural classification remains incomplete by one byte.
