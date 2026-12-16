# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass-001 · current source reviewed

The frozen map and state match the current inputs, SHA-256 9ea5ac47ec7d04900e2d5d59c82ced0e06f6bc106a0573f6d31c344c3cae07ec. The [assembly](source/game.asm) covers the header and all sixteen physical PRG banks. The [inventory](review.json) retains 985 scaffold regions. Its 1,376 unit segments cover 131,088 bytes without a gap, including two explained unknown bytes. There are no deferred source ranges. Editorial acceptance remains pending.

Read all 12,686 instructions in bank order and checked the corresponding data records, transfer counts and consumer references. The changes include 712 named code entries and blocks, scoped scratch names, controller and register symbols, and 34 inline dispatch tables expressed as handler words. Representative paths include [password checking](source/game.asm#L6111), [sound release scaling](source/game.asm#L10429), [return-address dispatch](source/game.asm#L12348), [chunked PPU transfers](source/game.asm#L13925), [actor detours](source/game.asm#L15035) and [cross-page door lookup](source/game.asm#L18099). Mechanical names describe observed data flow or static contracts. See [unresolved meanings and redirect questions](uncertainties.md).

The configured verifier [rebuilt the edited source byte-identically](verification.json). The final source SHA-256 is 7467b04bdbac53b211a3311d8697bf377a0c4dbeed425fa713078fa89b2ce056. The [reading copy](reading-after.asm) was refreshed after verification. Final audit was deliberately reserved.

[Round-one notes](round1/notes) and the local drafting aids use 16 KiB page and CPU keys against the frozen baseline. The assembly and inventory are authoritative. The retained draft writer now emits only draft files in round1. The historical extend.py patch was already applied to the writer.

## Round 1 · final editorial acceptance

The [editorial review](editorial-audit.md) supersedes the earlier pending status. The [audit](audit.json) passed for all 985 regions and 1,376 unit segments, with editorial_audit and byte_identical both true. [Verification](verification.json) covers game.asm (b99ff9af) and roles.inc (6f92cc46). The [reading copy](reading-after.asm) includes both. Redirect findings are incorporated. No pending readability ranges. Classification still excludes the two singletons.
