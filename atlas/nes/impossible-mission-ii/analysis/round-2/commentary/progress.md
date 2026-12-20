# Round 2 · pass-002 handoff

All 143 regions and 819 units reviewed in [game.asm](source/game.asm). No classified source deferred. Code 28,512 bytes, data 37,038 including header, image 65,536 and [two explained unknowns](uncertainties.md). Editorial review followed redirect, as recorded below.

Preserved the [prior baseline and review](../analysis/round-1/commentary/) before preparing. Compared physical ranges and unchanged evidence, checked every instruction against the ROM decode and refreshed all source references. Reused 805 prior units, added six BRKs, six data spans and split out ClearLiftPassengers and SetFacingStride. Updated music selector arithmetic, diagnostic callers, reward scratch aliases and column limits. Added detail to lift, collision, audio, panel and drawing helpers. The [local migration](../analysis/comment2.py) is specific to the frozen pair and should not be reapplied over edits.

[Fresh byte-identical rebuild](../analysis/commentary2-verification.json) and [reading copy](reading-after.asm) complete. Both frozen inputs match current files. Free space 24G before and 23G after, scratch 1.1M throughout.

## Final editorial acceptance · pass-002

The [final audit](audit.json) passed with a byte-identical rebuild of all 131,088 bytes and a refreshed [reading copy](reading-after.asm). All 143 regions and 819 units reviewed. The earlier verification records the pre-redirect source. The two frozen inputs still match. Structural classification remains incomplete at file $50C3 and $6B4D as detailed in [redirect](../analysis/redirect/r2/review.md).

[Editorial edits](../analysis/editorial2.py) preserve redirect line references and update inventory locations. Both panel exits now account for either closing button. The digit handler distinguishes a skipped draw from a hidden sprite. Added console button codes, actor duration and pose fields, dispatch and digit scratch aliases, and pointer halves. Distinguished 29 actor handler words from the larger allowed selector range and explained the two no-op handlers. Checked alternate operand entries and the isolated returns. Consolidated CHR page notes. No pending editorial ranges or classification edits.
