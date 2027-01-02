# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 • First edit checkpoint
The fixed window (physical 114704..131088, slots 14 and 15) has linked branch and routine symbols, local overlays and stage prose including scene decompression, scheduler, renderer and music driver. Commentary verify returned byte_identical on game.asm SHA-256 812c731e0f939452f17f00f0875983b651432d328dd30d49b203c9db9a1ac4c4. Cross-window references, symbol refinements and editorial review still pending. Unknown notes included. Remaining header, pairs 0..6 and CHR need review. No toolkit issues found.

Resume details in analysis/c1/README.md. The source edits are held as address-keyed names, prose and aliases to make later round migration possible. No map changes.

Pair 1 and 2 labels and comments, and initial pair 0 edits verified byte-identical (game.asm 9c3a0b66a6eeb197eb507be036e9cec200074d5358e0e1593617402fc2291970). Remaining pair 3 through 6, pair 0 data and alias refinements, inventory and final editorial checks.

Pair 3 and 4 labels, comments, RAM and overlays verified together. Source a8874e1cb5227806631ee28407c63e952bfcf42294fd24abb998288a71ae23e3 byte-identical. Pairs 5 and 6 pending plus data and cross-reference refinement and inventory.

Pair 5 annotated and verified with contextual aliases (game.asm 15dff7f71a21a11ebb7437b4307f6556211d9cdc2d06d681595e034ce45a3b54). Pair 6 and global checks pending.

## Round 1 • pass-001 commentary handoff

Current-source readability is complete. The earlier pending entries above are historical checkpoints. All 1,303 physical regions have source anchors and review summaries. The 2,052 units include routines, continuations across region boundaries and data structures. The header, every PRG pair, the fixed window and all 32 CHR blocks are covered. This includes 25,704 instruction starts and the existing generic data. Eleven gaps totaling thirteen bytes remain structurally unknown and have individual explanations. No outstanding classified-source readability ranges. Final editorial acceptance remains pending. No audit run.

Both frozen comparison files match the current map and state at SHA-256 64bf4b1b40d5a2069929632b374207bf31edf2b81c60d357269b04f71f349212. The latest commentary verify reported byte_identical for game.asm SHA-256 241ff9f660c387257c7f5ebe6ec460711b9a45ec4b5e3100711f7fdff5050e3b, yielding original ROM SHA-256 e94ca84505098185858bfaac91e9f196052d3aa4b33e01927d6916c8bb22ce50. The subsequent read refreshed reading-after.asm. The complete source body was checked against it. Neither map nor ROM changed.

The reading-copy review caught shared scratch names from unrelated contexts, missing secondary dispatch entries, a biased bracket mask lookup, and the wrapping literal edge case. Follow these paths in source/game.asm. The reading copy adds two lines.

* Lines 2422 and 4910 cover selection of eighteen ranking entries, high-bit exclusion, tie order and the profile's packed fields.
* Lines 7973–8002 distinguish bracket completion bits, successor nodes and paired team slots. Lines 8671–8763 show how team totals select packed game bits.
* Lines 16435 and 16786 separate signed multiplication and the four-byte result from the actor update that snapshots position, dispatches and rolls back a blocked move.
* Lines 24939–25025 convert target differences into six-bit fractional steps and recover pixel coordinates without losing the accumulated fractions.
* Lines 26597–27095 and 27822 show how formation timing and movement interact with five-byte commands read from a different pair.
* Lines 33521 and 34455–34560 cover metatile addressing, attribute quadrants, two-bit control fields, literal counts and compressed-storage references. Lines 35880, 39496 and 39648 cover task starts, sound envelopes and team-stat allocation.

No new toolkit issue. Unconfirmed meanings and bounded redirect questions are in uncertainties.md. Game-facing interpretations remain tentative where only arithmetic, storage and branch effects are established. Analysis/c1 retains the local editing record for future comparison.
