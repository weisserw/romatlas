# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Pass 001 in progress. Reviewed compact control flow for banks 8–15 and wrote routine mechanisms in analysis/c1/notes. Staging shared operands and inventory. All ranges still pending integration and verification.

## Pass 001 current-source readability complete

Reviewed all 960 physical entries, covering the header, PRG 0–15, CHR 0–15 and 27 unresolved ranges. [Inventory](review.json) records 1,244 unit records including splits at classification boundaries. [Source](source/game.asm) contains 20,040 instructions with 2,501 code labels, 330 symbolic dispatch words and localized operand aliases. Reviewed control flow and data consumers using the frozen listing, compact instruction summaries, pass-001 tables and gameplay records. The local analysis/c1 working files describe this edit batch only. Preserve source and review for carry-forward, as replaying the initial builder would overwrite later edits.

The player update distinguishes damage, grip, input and terrain paths. The task dispatcher pairs bank values with slot entries. TransposeNote separates signed semitone adjustments from period scaling. Reset's indexed stores wrap to zero page to build the masks used by player BIT tests. Camera projection, text consumption, script uploads, graphics, actor behaviors, scene handlers and sound command returns have mechanism notes. Data comments cover both specific structures and the limits of known packed layouts.

[Verification](verification.json) passed byte-identically, source SHA256 a99be1d9719bc7bd505e59447165dd3e3005d582460bc01d1868fa4891853812. Refreshed [reading copy](reading-after.asm). Final editorial audit remains pending. No classified source deferred. See [uncertainties](uncertainties.md) for remaining meanings and redirect questions. The 296 unknown bytes and map are unchanged.
