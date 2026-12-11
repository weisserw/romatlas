# Round 1 commentary handoff

Full current-source readability complete; structural classification remains incomplete.
All408 scaffold entries reviewed:64776 classified bytes, including8511 code bytes /
3951 instructions. All776 unknown bytes /20 spans retain honest uncertainty notes.
125 functional code units cover initialization/scene dispatch, movement/collision,
selection/rescue/messages, text/VRAM/layout, NMI/reset, sprite renderer/clipping and
music/effects.569 code/path labels,370 shared symbols,28 contextual scratch aliases,
18 constants. No remaining readability range; final editorial acceptance remains pending.

Buildable local [source](../commentary/source/game.asm),
[symbols](../commentary/source/symbols.inc),
[refreshed reading copy](../commentary/reading-after.asm),
[review inventory](../commentary/review.json),
[scope record](round1-commentary/review-scope.json).
Fresh final [verification](round1-commentary/verification.json):ok=true,
byte_identical=true. [Hash checkpoint](round1-commentary/handoff-hashes.json).
Frozen commentary before/baseline/state preserved. Current map unchanged:
SHA256 d078fdd8ecdd9a34b43dbfdf043944ab5291af5b9d6b36abd82e3550811a67cc.
Internal state unchanged; ROM unchanged. Source naming does not alter classification.

Examples: RequestScene explains scheduled versus committed scene state;
DrainVramQueue explains high/low/count/payload and increment32;
PrepareMultiTileSprite explains header, clipping and signed tile steps;
ResolveLayoutTables names the five parallel tables. Cross-consumer checking fixed
quadrant aliases ($6A TL,$6C BL,$6E TR,$70 BR). Generic storage notes retain uncertain
schemas, and consumer-base names never assert new physical table boundaries.

[Unresolved meanings](../commentary/uncertainties.md): sound modulation/effect indirect
selectors and overlapping table views; exact rescue/object subtype names; unrecovered
original layout schemas. Existing R1-L001..003 in [leads](leads.json) remain open.
Read sound consumers and known callback contracts before bounded redirect checks;
no lead was rejected/exhausted here. Reuse [disassembly handoff](handoff-round1-disassembly.md),
[data-role evidence](round1-disassembly/data-role-review.json) and
[scenarios](scenarios.json), rather than repeating whole histories.

[Toolkit report](toolkit-issues.md): unchanged one documentation/API-validation issue
TK-001, no blockers or new issues. No toolkit/ROM edits, archives or publication.
