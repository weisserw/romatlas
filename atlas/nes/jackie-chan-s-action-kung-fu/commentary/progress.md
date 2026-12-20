# Round 4 commentary

Both frozen inputs changed. Preserved [pass-003](../analysis/round-3/commentary/) before preparing pass-004. [Comparison](../analysis/r4/comment.py) confirmed the generated assembly changed only at the two Manual Data notes. Retained prior review for 1,144 unchanged entries. Revised the cancellation and sweep notes in place, keeping every source location stable. No new symbols or deferred ranges. See [uncertainties](uncertainties.md) for unresolved structural roles, selectors and formats.

[Editorial review](editorial-audit.md) and [audit](audit.json) passed across all 262,160 bytes, 1,146 regions and 1,526 unit records with 801 distinct names. Units cover 40,306 code bytes and all 370 distinct direct call targets. [Rebuild](verification.json) matched fc9a9d84147840282842105777a15a9be540c6343098b3a92700320c2ad6c791. [Reading copy](reading-after.asm) refreshed.
