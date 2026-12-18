# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 — pass-001 current source reviewed

Prepared from matching map and state, SHA-256 03e7781ef61d204a42ad9db2c2496d50e5883e5fcd668a3c97acba7c36f4216b. The frozen copies, map, input and state have not changed. The full scaffold in [review.json](review.json) covers 875 code spans, 116 other classified spans and 23 unknown boundaries. All have source locations and explanations. The 1,602 unit fragments include 930 distinct named code entries and continuations. They can cross provenance boundaries. No pending current-source ranges. Final editorial audit remains pending.

[Assembly](source/game.asm) and [field definitions](source/fields.inc) cover 20,871 primary instructions, all direct control targets and the alternate entries within BIT operands. Program constants include page selectors, input masks, field offsets and transfer sizes. Preserve absolute and zero-page prefixes when porting the listing. Page labels describe 16 KiB selections and the adjacent brackets give physical 8 KiB contexts. A question mark leaves a slot unconstrained. Shared fields have short lifetimes and may change role between menu, audio, drawing, editor and play paths.

The source explains the serial-write retry after an interrupt, the menu's two levels of indirect indexing, the editor's forty-three-byte records, fixed-point projection, the distance square root, paired score handling, audio period interpolation and the sprite and pattern transfers. Specific game interpretations of some movement flags, sound commands, panel variants and mixed payload tails remain uncertain. The [redirect question](uncertainties.md) narrows the high-byte table at the edge of a two-byte unknown. No structural decision made. The 43 unknown bytes are the same as pass-001.

The initial annotated build and subsequent branch and field refinements passed byte-for-byte comparison. [Final verification](verification.json) reports 54295bd0a655393e294956cfcbf477b35af51bdfa92ebbee75fe93b4630be79b. [Reading copy](reading-after.asm) refreshed. Local authoring records in analysis include notes1.txt, ram1.txt, branch1.txt and detail1.txt. The emit1.py script materializes this particular initial pass from those records and its helper. Do not rerun it over later edits or a changed map. polish1.py and refine1.py are one-time historical changes already incorporated, not further build steps.
