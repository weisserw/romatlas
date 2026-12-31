# Round 2 commentary · pass-002

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

[Disassembly](../analysis/disassembly-2.md), [baseline identities](manifest.json), [prior commentary](../analysis/round-1/commentary/progress.md). Both map and state changed. Preserved the entire previous tree before preparation. Compared physical intervals, phase evidence, CPU views and generated bodies. Carried 792 matching records and reviewed 70 changed or dependent records, including the previously detached screen payload. Rechecked longer carried paths and clarified strike geometry, transitions and audio channel priority. Draft scripts are pass-specific. Maintain the assembly directly.

[Inventory](review.json) covers all 862 regions and 1,815 reviewed units. [Source](source/game.asm) contains 14,630 instructions in 30,064 code bytes, 232,094 classified non-code bytes and two explained unknown bytes. No classified readability backlog remains. Final editorial acceptance subsequently passed. See [audit](editorial-audit.md).

[Fresh byte-identical verification](verification.json) passed against the unchanged 262,160-byte ROM. Source SHA-256 06d899df6c565b6009f919e372418b069cc185c70bfcc9d7ab1dad742a9c436a. Checked the [refreshed reading copy](reading-after.asm), which adds two lines to the following source locations.

* [Old screen decoder](source/game.asm#L4322) takes a stacked address, expands escaped runs into cartridge RAM and mirrors all 64 attribute bytes. [Live emission](source/game.asm#L21022) advances its count earlier and mirrors 63.
* [Gate arithmetic](source/game.asm#L5279) and [command reader](source/game.asm#L5459) explain timer borrow, overwritten low result, four-byte loop frames and iteration skips. [Envelope boundary](source/game.asm#L23290) accounts for the missing jump opcode before the parallel suffix.
* [Sprite selection](source/game.asm#L7800) explains small positives selecting row eight. [Timed updates](source/game.asm#L8058) show release, phase thresholds, reverse OAM traversal and input exit.
* [Menu sweep](source/game.asm#L23995) extracts related records and calls the frame and text routines. [Frame building](source/game.asm#L5958) follows tile coordinates to the terminated row buffer. [Live audio](source/game.asm#L22440) distinguishes active rests, direct overrides and full reloads.

[Uncertainties](uncertainties.md) retain the unresolved bytes and displaced service assumptions. No ready leads consumed or produced. [No toolkit issues found](../analysis/toolkit-issues.md). Free space 19 GiB, scratch 115 MiB.
