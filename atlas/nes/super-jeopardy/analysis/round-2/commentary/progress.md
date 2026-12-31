# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Pass-002 current-source handoff

All 149 regions and 802 units reviewed. No pending readability ranges. The [previous commentary](../analysis/round-1/commentary/progress.md) was preserved before preparation. [Range comparison](../analysis/c2/carry.py) checked the generated assembly difference, physical boundaries, execution views and labels before transferring unchanged work. The four former gaps were reviewed as code in MMC1 [12,13,14,15]. Thirteen more data units now have individual notes. Verification after both edit batches was byte-identical. Fresh [verification](verification.json) reproduced f03646696111e7c69f1f346d129a9a09ecc76e8ff2f05fb15fb1a72fb30fd9bb. Both frozen files match pass-002. Final editorial audit pending.

Checked long stretches, data slices and representative paths in the refreshed [reading copy](reading-after.asm). Subtract two lines for [source](source/game.asm).

* 1339–1376 shows cue selection and optional per-voice pointers. 4489–4523 follows the record index and tier through anchor selection to queued text.
* 5257–5272 distinguishes the six NOP cycles from return overhead. 5654–5726 tracks editor slot wrap, exclusions, reload and the jumps bypassing the three extra returns. 14165–14178 gives the position arrays.
* 9504–9542 corrects the score test. The prefix sum can match minus. The final zero test requires equality with the padded-zero sum, even when the total exceeds it.
* 12625 onward traces prefix search. 14391–14403 connects ten board pointers to nine two-row templates.

9,690 instructions, 20,593 code bytes and 241,565 non-code bytes. [Uncertainties](uncertainties.md) include two unknown bytes at reading lines 4653 and 7215. No new structural leads or toolkit issues.

## Final acceptance • pass-002

[Editorial review](editorial-audit.md) and [audit](audit.json) passed. 149 regions, 802 units, refreshed reading copy, byte-identical rebuild. No pending editorial work. Two ambiguous bytes remain.
