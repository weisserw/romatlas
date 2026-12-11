# Round 1 commentary in progress

Frozen baseline: maps/round1-disassembly-handoff.json, SHA256
d078fdd8ecdd9a34b43dbfdf043944ab5291af5b9d6b36abd82e3550811a67cc.
All 408 physical scaffold entries retained; maps/current.json and analysis/state.json untouched.

The first complete source read covered all 3951 classified instructions, generic data,
text, vectors, header and four CHR banks. Authored 125 functional units covering scene
initialization, maze movement/collision, selection/rescue/message handlers, text/VRAM,
layout expansion, NMI/reset/callbacks, OAM clipping/rendering and sound sequencing.
Added 569 code/path labels and 349 shared RAM/hardware/table symbols; table bases identify
consumers without inventing structural boundaries. Unknown spans have explicit retention
notes and remain unknown. No gameplay execution or new classification was attempted.

Initial coherent source-edit verification passed byte-identical. A second semantic check
is in progress for sound pointer/context names, frame timing, incidental array aliases,
branch targets and region review inventory before handoff. Review credit is not yet
finalized; final editorial audit remains pending. Current-source phase must continue.

## Completed current-source review and handoff

All 408 inventory entries reviewed, covering 64776 classified bytes (8511 code bytes,
3951 decoded instructions), with all776 unknown bytes explained at their20 exact
raw spans. No remaining readability ranges or pending classified units. The 125
functional code units are split across the inventory without treating every branch
as an independent routine. Source contains569 named code paths,370 shared address
symbols,28 contextual scratch aliases and18 constants.

Consistency checks caught and corrected the metatile quadrant alias order: $6A is
top-left, $6C bottom-left, $6E top-right and $70 bottom-right. The vertical-increment
nametable renderer and horizontal strip queue corroborate this ordering. Scene
callback targets, OAM fields, input bit order, clipping stack escape, sound ownership,
frame/PPU timing assumptions and all remaining numeric memory operands were checked.
Neutral scratch aliases remain where memory is reused; ROM table-base names are
consumer descriptions, not newly classified structural extents.

Fresh final verification: ok=true, byte_identical=true. Buildable source:
[source/game.asm](source/game.asm), [shared symbols](source/symbols.inc).
[Verification](verification.json) and refreshed [reading copy](reading-after.asm).
Immutable phase evidence: [scope](../analysis/round1-commentary/review-scope.json),
[verification](../analysis/round1-commentary/verification.json),
[hash manifest](../analysis/round1-commentary/handoff-hashes.json).
ROM, current map and internal state unchanged from the frozen baseline.

[Uncertainties](uncertainties.md) records sound indirect-selector/table domains,
partly inferred rescue/object meanings and incomplete generic storage schemas.
These do not leave classified source unread. R1-L001..003 remain open; no lead was
rejected or exhausted here. Structural classification remains98.82%; final editorial
acceptance/archive audit remains pending and was not invoked. No new toolkit issue;
existing TK-001 is one documentation/API-validation finding, no blockers.
