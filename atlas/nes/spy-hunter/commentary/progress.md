# Commentary progress

At preparation the verified baseline had all semantic review entries pending.

## C1 — pass-001

Completed review of every current region in [source/game.asm](source/game.asm) and [symbols.inc](source/symbols.inc). The full file interval [0,65552) has 655 reviewed scaffold regions. The 291 code units and 54 data or image units span 796 inventory fragments split at the evidence boundaries. There are no deferred ranges. All 8,308 decoded instructions and 1,201 distinct direct and inline targets were checked. All control and memory operands now use symbols, including intentional scratch aliases. The earlier pending status describes preparation only.

[DispatchInline](source/game.asm#L1418) and its five word tables now explain the consumed return address. [QueueCourseRow](source/game.asm#L9623) links terrain unpacking to the video queue and [TickVoice](source/game.asm#L8724) distinguishes logical voices from hardware channels. Names for probable game objects describe the observed mechanics. See [uncertainties](uncertainties.md) for the remaining interpretation limits and redirect questions. [Review](review.json) keeps the original physical partition and provenance. Local editing records are under analysis/c1 and the buildable tree is authoritative.

Both the first symbolic build and the final [verification](verification.json) were byte-identical to pass-001 input fe4fe0e869cf299e9a72b4a1d268c65329b0c304a3a661fae773947aec197e2b. Refreshed [reading copy](reading-after.asm) after the last edits. Final editorial audit was pending at this handoff.

## Final acceptance after R1

[Editorial audit](editorial-audit.md) passed with 655 reviewed regions and 800 unit records. R1 refined main and alternate sprite bounds, motion selection, transfer and equipment behavior and duplicate data. The original C1 inventory credit is retained with updated source locations and four nested structures. [Uncertainties](uncertainties.md) records the dispositions of C1-Q1–3. No unreviewed ranges, open classification leads or known editorial defects remain. Final commentary.py audit returned editorial_audit=true and byte_identical=true, SHA-256 fe4fe0e869cf299e9a72b4a1d268c65329b0c304a3a661fae773947aec197e2b. It refreshed [reading-after.asm](reading-after.asm) and [verification.json](verification.json).
