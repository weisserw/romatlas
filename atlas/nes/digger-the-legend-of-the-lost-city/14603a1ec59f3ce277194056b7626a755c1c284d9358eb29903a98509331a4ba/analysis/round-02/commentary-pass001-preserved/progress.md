# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 inspection checkpoint — editing in progress

Phase: commentary. All 10,835 generated source lines were inspected, across the four 32 KiB AxROM views (physical PRG banks 0..3, 4..7, 8..11, 12..15). Source edits and review credit are not yet complete. Frozen baseline verified byte-identical at preparation.

Established functional groups: bank0 NMI frame-pointer dispatcher, reset/RAM trampoline copy, title/cave/bonus transition chains, fixed point player movement and terrain probes, camera/PPU buffering, palette fades and decimal HUD counters; bank1 timed controller-pattern parsing and four-channel APU command interpreter; bank2 three-slot actor spawn/collision/AI, map-quadrant lookup and tile mutation; bank3 dynamic pattern animation, OAM assembly, cave events and HUD builders. Meanings beyond mechanical roles remain tentative. All unknown intervals remain unknown, including tables referenced by classified consumers.

Durable working entry explanations and symbol decisions: `analysis/commentary-round-01/edit.py` currently contains bank0 reviewed functional notes. Immediate frontier: apply these bank0 comments/names and safe operand aliases to source; add bank1..3 notes, inspect address/length/label boundary validation and verify. Exact remaining readability scope until application is the entire classified inventory in review.json (398 code intervals, 22 data intervals), plus 297 unknown boundary notes. No redirect handoff is authorized by this checkpoint. Final editorial audit remains pending.

### Saved source explanation batch

Applied 546 manually inspected functional entry labels/comments across every one of the 398 classified code intervals in all four CPU views. Source batch verified byte-identical (`commentary/verification.json`, current source hash in that report). No classified interval lacks an entry explanation. The notes cover meaningful internal entry points as well as fragmented continuations; unclassified callees are explicitly described as unknown rather than reconstructed. Working generator/entry decisions retained under `analysis/commentary-round-01/`.

Remaining frontier: consistently replace understood RAM/hardware/table/entry operands with symbols; add descriptive internal control-flow labels; explain all 22 Data and 297 Unknown intervals without changing classification; finish review.json routine records/source references, reverify and refresh reading copy. Final audit remains pending.

## Round 1 current-source readability completed

All 398 Code intervals (17,821 bytes), 22 Data intervals (2,433 bytes including header), and 297 Unknown intervals (110,834 bytes) have been reviewed. The full-ROM scaffold remains intact: 717 reviewed entries and 546 compact functional-entry units with physical ranges, effective bank contexts and current source locations. Every currently classified instruction belongs to a reviewed explained unit; unknown bytes remain unknown. Editorial audit stays pending for terminal acceptance.

Source has descriptive functional and internal control labels, consistent CPU RAM/hardware/table aliases and established button/state constants. Mechanics now cover dispatcher/reset/title/cave/bonus transitions; player fixed point motion and terrain contacts; scrolling/PPU/palette work; title timed-pattern input; four-channel audio interpretation; actor spawn/behavior/contact; tile mutation and replay input; dynamic pattern/OAM construction; collectible/bonus/completion/HUD flows. Comments preserve partial-fragment boundaries and explain callers' scratch/flag/count contracts. Generic data retains its reviewed fallback semantics.

Concrete corrections during review: level metadata is a contiguous 25-byte copy, not a sparse copy; spawn-list value is an inclusive last index with zero disabling the family; bonus coordinate lookup returns Z rather than a universally zero A on no match; the secondary-object movement obstacle helper's name now matches its consumers. These corrections are applied in source and review summaries. Full inspection was reused; no additional gameplay/disassembly was run.

Remaining readability gaps: none for this checkpoint. Unknown game identities and structural follow-ups are documented in uncertainties.md and the phase handoff. Final verification/reading-copy results are recorded in analysis/round-01-commentary-handoff.md. Do not run the final audit until terminal editorial/archive acceptance.
