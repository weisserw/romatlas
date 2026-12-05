# Round 001 commentary — current-source readability complete

Baseline: pass-001-disassembly. All currently classified source is named and
explained: 723 code regions / 15,065 bytes; 36 data regions / 11,487 bytes;
87 text regions / 2,493 bytes. Total 846 classified regions / 29,045 bytes.
The full 1,145-entry review scaffold is preserved. Unknown entries have reviewed
boundary/uncertainty notes only; the 233,115 unknown bytes remain unclassified.

246 individually written routine/fragment contracts cover all 6,653 emitted
instructions. The source now has 1,074 bank-aware routine/branch/continuation
labels and 328 hardware/RAM/field/constant/lookup aliases. These counts check
scope; the behavioral explanations and source inspection establish readability.
All meaningful classified routines and structures have local explanations;
missing tails, context contracts, generic-data roles and unknown game meanings
are explicit. No classified readability batch remains deferred.

The source explains screen scheduling/NMI continuations, menu/name editor flow,
question text wrapping and dare routing, score/message layouts, PPU transfer
variants and RAM operand patching, sound stream/modulation commands, metasprite
record traversal, Gorilla frame/motion paths and course timer/parallax/control.
Concrete consistency fixes included portrait service $0c versus RAM initializer
$09, the menu dispatcher after its preceding RTS, the presentation frame entry,
and the HUD loop's branch to INY. Forced instruction widths, mapper aliases and
exact unofficial bytes were retained.

## Representative source contracts

- [B00_EditTeamName](source/game.asm:1591): A two-row, 15-column keyboard uses held directions with a debounce delay and newly pressed action buttons for acceptance. Columns wrap; vertical input toggles row. Map keyboard tiles to the name encoding, append at most nine characters, and handle DELETE and END. END rejects empty/all-$ff names. Update the cursor from row/column tables. The delete path has an unknown gap, so its full length-update behavior is not claimed.

- [B00_RenderQuestionText](source/game.asm:2395): Write the pending tile at its saved PPU address, run frame services, then consume the decoded text buffer at $0100. Commas divide answer lines; $5b and $40 map to display punctuation. Advance within 22-column rows and measure the next space/comma-delimited word to wrap it as a unit. Three delimiters lock input and initialize the answer cursor. Compute PPU row base plus column with carry into the high byte.

- [B00_CopyPanelTiles](source/game.asm:3289): Copy exactly 36 source bytes through SourcePtr into MenuTileBuffer. Add TileBias to ordinary bytes while preserving $ff entries. The $ff test is per tile, not an early terminator.

- [B01_PreparePortraitTransfer](source/game.asm:7302): Skip when TileTransferPhase is $ff. Combine selected slot, buffer side and transfer phase to form a PPU address and source pointer; patch sixteen consecutive operand pairs into the RAM program at six-byte strides. Advance through four phases, then mark completion. The program body/format outside these patched operands remains unclassified.

- [B05_UpdateChannelModulation](source/game.asm:8438): Apply enabled pitch/envelope effects before writing APU registers. The visible pitch path adds a signed step to the timer, reloads tick counters and reverses the step periodically. Envelope modes approach a target volume or add a step until a repeat count expires. Suppress music-register writes when an effect owns the channel; update timer-high only on a change. Missing subpaths are left unknown rather than given instrument meanings.

- [B05_BuildMetasprites](source/game.asm:9190): Visit twenty object slots, skipping nonzero X/Y high bytes. Resolve shape through separate low/high pointer tables, apply origin offsets and emit four-byte OAM records until a zero shape tile or OAM wrap. Combine object palette and flip bits with record attributes. Horizontal/vertical flip variants use different coordinate signs. Hide unused OAM by writing $f8; source tables are not fully classified.

- [B06_GorillaFrame](source/game.asm:10139): Advance frame/palette and select normal or result drawing. In play, choose each side's background pose, clear pattern seams, run banked controller/metasprite/result-animation services and sound. ResultFlag enters cleanup and the timed return to bank 0; otherwise update the two players' control/pose/motion state and wait for NMI.

- [B07_AdvanceParallaxScroll](source/game.asm:12744): Copy velocity to a work pair, optionally move object 0 left and hide it on underflow, then integrate full-speed foreground scroll with carry into CoursePositionHi. Halve the work pair successively to integrate half-, quarter- and eighth-speed bands with separate fractional accumulators.

- [B07_PrepareObstacleTransfer](source/game.asm:13180): Select destination buffer side from course parity and source image from the current obstacle ID. Patch 32 consecutive source operand pairs into the RAM program at $0680 using six-byte strides. Advance source offset by $20 per call and finish after six high-byte pages. Carry propagation and the program's split high/low pointers are preserved.

## Verification and remaining uncertainty

Fresh final `commentary.py verify` passed with `byte_identical: true`.
[verification](verification.json) is bound to source SHA256
`b0f1285c4c1af288d13c787084d135b52fe3ed67d34b598afb7cb4e8bb993e00`.
`commentary.py read` refreshed [reading-after.asm](reading-after.asm); its body
matches source with the standard reading-copy wrapper. Input, maps/current.json
and analysis/state.json hashes still match the frozen manifest. See
[integrity](../analysis/commentary/handoff-integrity.json) and
[review scope](../analysis/commentary/review-report.json).

[C001 and remaining meanings](uncertainties.md) document two static Code/table
boundary conflicts, audio/animation identities, unknown RAM templates, generic
uniform data and incomplete message/record extents. These are not readability
omissions. C001 is a precise redirect priority; no classification was changed.
Prior leads R001-L07/L08/L05 remain active. This phase did not execute redirect.

Final editorial audit remains pending; no final audit/archive/publication was
run. Whole-ROM classification remains incomplete at 11.08%. No new toolkit issue:
NES-001 is the existing confirmed documentation/API bug with a tested workaround,
zero suspected bugs/missing features and no blocker. No toolkit modifications.
No emulator process is required. Scratch 64KiB, retained round evidence 710MiB,
free disk 28GiB; no cleanup performed.
