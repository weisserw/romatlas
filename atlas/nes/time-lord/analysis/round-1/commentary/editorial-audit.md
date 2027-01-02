# Pass 001 editorial acceptance

The current and frozen maps and stores all have SHA-256 14940919dc88b50ddafd0f6067f7bf8b23ae5f029514a2d67829329667074471. Reused the [full commentary review](progress.md) and checked complex paths in the refreshed reading copy.

- CallActionHook saves the command position below a synthetic return. The comments explain why the high byte comes first and how ReturnFromHook recovers the cursor.
- The first decoder review found unrelated movement names in the tree traversal. The revised DecodeSymbol explains the seven-byte refill displacement, bit order, child arrays and branch bitmap. ExpandTileCodes distinguishes literal zero from code zero, describes the repeat adjustment and counts the remaining blocks.
- NextVolume distinguishes inclusive horizontal bounds from open vertical bounds. SkipDepthPair uses the incoming carry to compensate for two different cursor positions. The tag overwrite and uncertain fifth increment are explicit.
- DecodeNote follows pitch and transposition through channel-specific noise conversion and explains why an effect defers hardware writes without stopping music.
- Checked symbol suffixes and both isolated returns. The physical gaps retain explicit explanations at reading lines 3262 and 5001. No editorial defect remains open in the reviewed scope. Unknown object meanings, unproven entries and packed-stream limits remain documented in [uncertainties](uncertainties.md).

Editorial acceptance covers the present source. Structural classification remains incomplete.
