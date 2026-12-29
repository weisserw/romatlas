# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass-001 · current-source review finished

Reviewed the full [listing](source/game.asm) against the [instruction ledger](../analysis/d1/flow.tsv) and region evidence. All 881 scaffold intervals, including the four explained unknowns, have review summaries and source locations. [Inventory](review.json) covers 804 code units including service slots and 125 named data units, counting unique starts once across provenance fragments. All 737 code regions have complete unit coverage. No pending classified ranges or known readability gaps. Final editorial acceptance remains pending.

The listing names all 638 direct subroutine targets, local branches, hardware and RAM operands, and indexed arrays. The fixed service table identifies the selected page and return convention. ReadAudioEvent and CheckVoiceOwnership explain the two-track sequencer. LaunchCueBall and ProbeTableMap connect power and spin to signed motion and cell masks. ReleaseContestBalls distinguishes the two input latches. Generic uniform runs have boundary notes. See [uncertainties](uncertainties.md) for the five unresolved bytes and interpretation limits.

Preparation, integrated source and refined source each passed byte comparison. Final [verification](verification.json) covered all 131088 bytes with ROM SHA-256 867e4ccbad4c5375438557353df11f096fa3ac58f4b588867f0ef1afd3030285 and source SHA-256 a2ce5367fc118acfdfaac834dfe553cea4f59be38d15e151fadd431013dd31cd. Refreshed [reading copy](reading-after.asm). Frozen map and internal state match their current counterparts. Local [annotation notes](../analysis/c1/notes) and [data descriptions](../analysis/c1/data) support the initial editing pass. Preserve the maintained source and inventory for subsequent edits. Do not reapply initial drafts over later work.

## Round 1 · final editorial acceptance · pass-001

The [audit](audit.json) passed with 881 reviewed regions and 1364 unit records, representing 929 distinct physical starts across provenance fragments. Reviewed all unit locations and confirmed full code-span coverage. The first audit attempt identified a redundant source directory prefix in the inventory. Corrected the locations relative to the source root and reran successfully. The fresh [rebuild](verification.json) matches all 131088 bytes and [reading copy](reading-after.asm) contains the current source exactly inside the toolkit's header and footer. Final source SHA-256 54bf531b0ba7f026e6abd911a026664d0d8825d49bde0f6f2a5f49f5fef9f7e5.

Updated the City award, linked [redirect evidence](../analysis/redirect/r1/review.md) in [uncertainties](uncertainties.md) and refined 91 local labels, including audio command handlers, menu choices and angle offsets. Reused pad and phase constants and preserved the source lines cited by redirect. Five unclassified bytes remain in four raw spans. The editorial review accepts their explanations without assigning a structural role.
