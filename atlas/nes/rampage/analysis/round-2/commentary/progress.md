# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 handoff • current-source readability complete

The pass-002 map and state both changed to ef60b01dee355f6d40fcbbce043e157bf27745c43fc43de6ecbe6042be0cadbf. Preserved [all round 1 material](../analysis/round-1/commentary/) before preparing this verified baseline. The frozen assembly diff isolated five changes. [Migration](carry.py) checked all unchanged physical extents and evidence, retained prior review, updated dependencies and remapped source lines. The maintained [source](source/game.asm) takes precedence over this one-time helper.

All 1,372 entries and 1,882 units in [review.json](review.json) reviewed. [Range check](check_ranges.py) matched every source location to a physical start, all 29,985 instruction mnemonics to the banked walk plus the six new instructions, and all 63,362 code bytes to reviewed units. Also covered 133,261 non-code bytes including header, padding and graphics. No classified work deferred. Final editorial audit pending.

In game.asm see the carry-preserving bypass at 16168, isolated audio zero at 24566, saved player pointer contract at 29812, strip return at 31291 and skipped screen NOPs at 34400. Clarified the comparator result and screen layout, named the energy thresholds, periods and tones and distinguished selecting the first player from restoring the saved pointer. [Limits and redirect question](uncertainties.md) cover the one unknown byte at $1C20E and unresolved game meanings.

Fresh commentary.py verify passed [byte-identical](verification.json) to af3a6dd82755df81d1be1def17336db953ab50001cd8f2f6654e91db7f8e65ad. Source SHA256 d33a14c75bf704fc4cb9319bfbc13bff247620349f22d67e42d419386f8f8424. commentary.py read refreshed the [reading copy](reading-after.asm). [Toolkit report](../analysis/toolkit-issues.md) — no toolkit issues found.

## Final acceptance
[Editorial review](editorial-audit.md) complete. [Audit](audit.json) passed all 1372 regions and 1882 units, rebuilt the current source byte-identically and refreshed the reading copy. R1-day remains structurally unresolved.
