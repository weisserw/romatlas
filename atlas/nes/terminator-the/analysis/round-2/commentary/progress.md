# Round 2 commentary handoff

C2 completed current-source review on verified pass-002. The [manifest](manifest.json) matches both current exports. The full [prior tree](../analysis/round-1/commentary/) remains local. Compared both generated baselines, checked physical boundaries and [carried](../analysis/c2/carry.py) review credit by offset and length. Updated all four changed scaffold records and affected callers, aliases and source locations. No map changes.

[Inventory](review.json) covers 719 entries and 1,247 units with no deferred readability ranges. All 12,166 instructions and classified data are covered. Phase 1 classifies 262,159 of 262,160 bytes. The single unknown remains explained at reading line 4472. [Uncertainties](uncertainties.md) records remaining limits. No new structural question. Final editorial audit remains pending.

## Checks in [reading-after.asm](reading-after.asm)

* Lines 3453–3585 show stage choice, eight fields, preserved flags and six pointers copied in pair four. Lines 1930–2160 follow projection through bracketing, both edge tests and weighted signed steering in pair zero.
* Lines 1660–1686 show how placement reads steering bytes. Lines 4472–4482 distinguish the other bank's table and unknown. Another alias at CPU $B6C5 affected two boss calls. Lines 17787–17791 and 17853–17868 now select AdvanceBossScroll at 2912 under pair one. SpawnStockItem belongs to pair zero.
* Lines 11109–11144 lead from the defeated slot through the biased units and tens lookups to AddScore at 2856. Decimal carry works leftward and the watched hundreds digit determines the life check.
* Lines 8763–8768 show the independent spin. Other checks included close combat around 7003, HUD segment count and padding at 7862, and command widths and fault handling from 12393. Checked long instruction runs and repaired gaps in combat, movement, audio, HUD and restart logic.

[Fresh verification](verification.json) passed byte-identically against acaf5fac5e6859b23b424e97b994723e923d314d6a0efb6912e14f5747f1039f. Source SHA-256 33b7537448c3ca4db9dcf33c2169e4f62e1b66bf9953bff157330ab46a9ebc4d. Reading copy refreshed successfully.

## Final acceptance

The [editorial review](editorial-audit.md) supersedes the pending status above. The [audit](audit.json) passed 719 entries and 1,247 units, rebuilt byte-identically and refreshed the reading copy. Classification remains incomplete.
