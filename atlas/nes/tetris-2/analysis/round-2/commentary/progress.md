# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## C2 on pass-002

The old and new map/state digests differed. Preserved [the entire C1 tree](../analysis/round-1/commentary/) before prepare. Compared both generated listings with their checkpoints. Only file [$008C9,$008D0) and [$1CBB9,$1CBBC) gained instructions. The [carry check](../analysis/c2/carry.py) matched every unaffected region by physical bounds, kind, identity, execution views and evidence. Reviewed both new contracts against [D2](../analysis/d2/results), separated the $008C8 singleton and revised the shared skip tail. Updated all line references. All 1,392 records and 2,556 units partition the image in their respective inventories, with header, all PRG and CHR, and nine explained singletons covered. No deferred source. Editorial audit pending.

Checked the full reading copy for long stretches without explanation. The longest are repeated far-call wrappers with pair and destination operands. Checked repeated planner descriptors, score rendering, chain filters, linked neighbors and paired sprites. At reading lines 2012–2044 clarified the extra row from the lower score half and the second column origin. At 18602–18688 distinguished SearchColor from the scratch column alias, and HitColorIndex from QueuedColorCount. The clearing loop uses the input cursor even when the output is shorter. Previous accepted explanations remain, including SimulateDescent 15583, AppendRun 24428, ResolveLinkedGroup 26224 and CallAcrossBanks 28786.

See [handoff](../analysis/commentary-2.md) for new source locations and limits. Fresh verify passed against the complete input. Source SHA-256 dfe6b2d852c94747f37c80bbce75c745917a571e0f006207b4b06c2a91623e60. Refreshed reading copy SHA-256 5adf1632e4bd695097740442a062e9e50ddd44a6cf79f3232ba6037cd97073ac.

## Final editorial acceptance after R2

[Assessment](editorial-audit.md) complete on unchanged pass-002. Corrected stale scratch aliases, the six-cell threshold, solo scoring query and versus coordinate conversion. Prior C2 line references from CartridgeHeader onward still apply. [Audit](audit.json) passed for 1,392 records and 2,556 units. Fresh [verification](verification.json) was byte-identical to input SHA-256 45fdc3bb616e939708b7e3e499ac13c550e13d7a9337c440c424081975c33b1b. Source SHA-256 1a0bb33ad1b2ee264c4af9f0aeef2899b6d54e3db5f9033540c8fccbd266412b. [Reading copy](reading-after.asm) refreshed, SHA-256 f9447d7f9d18541be5dff5ab6ec02cd92ce99148f63bfb1cdbdf426b2ed6be2d. No outstanding editorial items. Nine bytes remain structurally unknown. [Toolkit report](../analysis/toolkit-issues.md) — no toolkit issues found.
