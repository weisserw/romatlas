# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## pass-001 working notes

Baseline prepare verified. Reviewed instructions in compact CPU listings against the disassembly handoff. Stage prose and branch names for all code saved in ../analysis/c1/notes and common.py (keyed by 16 KiB page and CPU). Integration pending throughout physical 0..262160, including symbol substitution, data notes, reading inspection and inventory. No earlier review credit.

## Round 1 • pass-001 commentary checkpoint

Current-source readability complete. [Assembly](source/game.asm), [reading copy](reading-after.asm), [inventory](review.json), [verification](verification.json) and [uncertainties](uncertainties.md). The frozen state and map still match the active files. All 149 regions, including the six unresolved intervals, have source notes and 789 reviewed units. Every location and physical interval was checked. No classified ranges deferred. The final editorial audit remains pending.

The local assembly covers all 9,683 instructions in 20,586 bytes, the 241,565 classified non-code bytes and the nine unexplained bytes. Physical labels on binary slices are distinct from CPU aliases. Named scratch slots are reused by several unrelated helpers. The reverse cursor in QueueCenteredText and the direct and deferred forward renderers all place an even-width row one column farther right than left. The reading check corrected the discarded bit in this arithmetic, the carry in the middle tournament character, and the four-plus-three layout of attribute lists. Local working descriptions in ../analysis/c1 target the frozen pass only. Do not rerun the edit script on a later baseline or over subsequent manual edits.

Reading copy examples (subtract two lines for game.asm)

* 1378–1542 shows timed sound events, looping and stream calls. 2591–2623 distinguishes the directory, decoded PRG ranges and intervening material.
* 4503–4629 traces keyboard control through automatic entry, human selection and submission. 5843 onward follows the two NMI queue formats. 7607 shows the six-mask test, discarded return and callback change.
* 9329–9398 shows name indexing, carry, two reverse passes and both output buffers. 10517–10700 follows signed amount conversion through decimal division.
* 11999–12120 contrasts PRG cursor arithmetic with CHR mapping and PPUDATA priming. 12216 onward tracks typed alternatives and digit conflicts. 12438–12630 traces prefix accumulation, expansion and case changes. 14241–14317 connects the decoder and display routines to the tables.
* 13458–13655 explains the two independent backdrop cursors, literal escape and stop, then row records and signed centering.

Fresh verify and read succeeded. SHA-256 of the linked image is f03646696111e7c69f1f346d129a9a09ecc76e8ff2f05fb15fb1a72fb30fd9bb. Source SHA-256 is 6f008087a4c8e013e7d01c6c240723210eaff408f11dc5e8c2c3bbeffb775758. No new toolkit issues. Prior [NES-001](../analysis/toolkit-issues.md) still applies.
