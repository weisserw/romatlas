# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 • first source edit

Reviewed gameplay, bonus, movement, audio, scene decoding and rendering against pass-001 and its local evidence. Added names and mechanism notes throughout [the buildable listing](source/game.asm). First verification caught the wheel table high byte on the preceding zero load at physical 106712. Moving it to the carry addition restored identity, source SHA-256 39e919d16fb63481a7f9d6e0b2724dea8e2b1a141d991029845f2cbd7e9945bb. Follow-up in progress for alternate vector origins and entry labels, context-dependent scratch fields and inventory links.

## Round 1 • handoff on pass-001

All 619 scaffold entries reviewed. The 755 [unit records](review.json) include splits at evidence boundaries. No classified ranges deferred. The final source pass corrected the alternate upper-window origins and stub label positions, distinguished scratch aliases by consumer and named music, puzzle, movement and scroll constants. The [independent source check](../analysis/c1/check.py) walked 10,280 instructions and 1,246 code labels, confirming instruction locations against execution views, all direct ROM targets and branch labels, source links and storage order. [Result](../analysis/c1/check.log). The local edit scripts document the one-time batch on its matching input only.

[Verification](verification.json) passed byte-identically again after edits, source SHA-256 cc4196c71c4f7f163327e412733d95b36a718da9782f25d5b2aba1b554978f50. [Reading copy](reading-after.asm) refreshed. See [questions](uncertainties.md) and [handoff](../analysis/c1/handoff.md). Final editorial audit pending. No phase-1 map or state changes.

## Final acceptance on pass-001

[Editorial review](editorial-audit.md) and [audit](audit.json) passed on unchanged source after redirect. 619 reviewed regions, 755 reviewed units, fresh byte-identical rebuild and refreshed [reading copy](reading-after.asm). The unknown byte has a reviewed explanation.
