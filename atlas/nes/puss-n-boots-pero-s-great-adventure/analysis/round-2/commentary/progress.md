# Round 2 · pass-002 commentary complete

[Prior commentary](../analysis/round-1/commentary/progress.md) preserved in full. The [transfer](carry.py) checked both generated listings and all physical scaffold boundaries and evidence. Only 0x1FE20 changed. [Review](review.json) covers all 935 entries and 1,246 unit intersections. The local [instruction index](edit.py) checks 13,410 instructions across 796 code regions, plus 138 non-code regions and one explained unknown. The operand and symbol scan found no remaining bare direct hex operands or address suffixes. No pending readability ranges.

[Source](source/game.asm) lines 18148–18195 explain the normal count path and BreakOnInvalidBoxTag, including the overlapping return decode. Lines 10398–10401 explain pose sharing and six spawn aliases. Checked player reader, IRQ vector and frame return dependencies. See [limitations](uncertainties.md). No new redirect leads or toolkit findings. [NES-001](../analysis/toolkit-issues.md) concerns single-button requests, with the full buttons array as workaround.

[Fresh verification](verification.json) byte-identical to input SHA-256 ccf653ae372207fdbf2b8fa95a442c164686adce82a8e49aecdd4cb51ad158d8. [Reading copy](reading-after.asm) refreshed. Both frozen comparisons match current map and state. Classification remains incomplete. Final editorial review completed below.

## Final editorial acceptance

[Findings and edits](editorial-audit.md) cover slot selection, collision latching, animation, scroll wrap, sprite groups, door selection and the sound return. [Final audit](audit.json) passed, with all 935 regions and 1,246 unit intersections reviewed. Fresh rebuild byte-identical and reading copy refreshed. One physical byte remains unknown at 0x1C401. No new toolkit findings. NES-001 remains unblocked.
