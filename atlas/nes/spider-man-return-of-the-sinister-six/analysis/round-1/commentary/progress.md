# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 handoff, pass-001

Completed current-source review across 393,231 classified bytes and explained the sole one-byte gap. [Source](source/game.asm), [reading copy](reading-after.asm), [inventory](review.json), [open questions](uncertainties.md). All 989 scaffold entries have review credit and references, with 1,135 unit records split at scaffold boundaries where needed. No classified ranges deferred. Editorial acceptance remains pending.

Reviewed 10,356 instructions including paired-window crossings. Named the 1,504 distinct direct destinations, RAM fields and shared scratch uses. Replaced split dispatch bytes with symbolic entries for the controller, actor and scroll paths. The [sprite builder](source/game.asm#L6925), [audio timing](source/game.asm#L7650), [swing setup](source/game.asm#L11886), [actor loop](source/game.asm#L12902) and [Continue handler](source/game.asm#L5920) show how state flows across routines. Data review used indexed consumers, table spacing, pointer pairs, adjacent handler boundaries and record patterns. The original image stays local as the backing for binary ranges. The phase map and state still match the frozen inputs.

Fresh commentary.py verify passed byte-identically after the last source edits, then read refreshed reading-after.asm. [Verification](verification.json) covers game.asm SHA-256 c2c522a31db209a94a49c5c9f8b496be604020945a2bc8a3a48be3954d10d6d0. Checked the reading copy against source, full inventory continuity and code-unit lengths. No unresolved numeric control targets or generated region names remain. No final audit performed. [Toolkit report](../analysis/toolkit-issues.md) — no toolkit issues found.

Local analysis/read1.py, notes1, branches1, symbols1, romsymbols1, data1 and write1.py are drafting records tied to this exact baseline. The maintained source and review inventory are authoritative. Do not replay the scripts over later edits.

## Final editorial acceptance / pass-001

[Editorial review](editorial-audit.md) and [audit](audit.json) passed across 989 regions and 1,137 units. Incorporated the RAM meter presets, split offset arrays and palette-selector evidence. Corrected the victory song lookup and clarified audio command fallthrough. The source replaces the earlier handoff revision. Fresh verify, read and audit succeeded with a byte-identical image. Structural classification remains incomplete at physical 0x1C48A. No pending editorial ranges. [Toolkit report](../analysis/toolkit-issues.md) — no toolkit issues found.
