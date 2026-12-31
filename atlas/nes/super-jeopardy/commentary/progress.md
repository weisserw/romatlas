# Pass-003 commentary handoff

All 149 regions and 802 units reviewed, with no deferred ranges. Preserved [pass-002](../analysis/round-2/commentary/progress.md) before preparing the new baseline. The [comparison](../analysis/c3/carry.py) checked all 147 static records, generated source changes, layout and image, then updated the two manual Data records and remapped source references. Frozen map and state match pass-003. The [editorial review](editorial-audit.md) is complete. The [strict audit](audit.json) passed and refreshed the reading copy with a byte-identical rebuild.

Representative paths in the [reading copy](reading-after.asm), two lines ahead of [source](source/game.asm):

* 2873–2910 follows pad owner to name record, the old count to the last character and the new count to the tile blanked.
* 4605–4719 and 2710 connect the six-way dispatch to the counted keyboard rows. ResponseKeyColumns governs the extra width bytes. The second line adds 13 plus carry to the typed position.
* 7214–7240 uses ASCII bounds and a case mask. Every exit reaches CaseDone before the isolated byte. SetLockouts then writes participating slots in reverse.
* 11765–11804 propagates title page carry and selects the round’s amount. 12641–12696 follows prefix limits, binary search and the carry result. 14037–14074 traces appearance and layout to the attribute masks.

[Fresh verification](verification.json) rebuilt all 262160 bytes identically, SHA-256 f03646696111e7c69f1f346d129a9a09ecc76e8ff2f05fb15fb1a72fb30fd9bb. Reading copy refreshed. The map covers 20593 code and 241567 non-code bytes under the explicit exception. [Uncertainties](uncertainties.md) include the two isolated bytes and unconfirmed resource and gameplay details. No new structural leads or toolkit issues.
