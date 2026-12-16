# Commentary progress — round 1 complete

Current phase completed: commentary on pass-005. ROM classification is unchanged:
69.45% (182,077 / 262,160 bytes); 80,083 bytes remain unknown. Input handoff:
../analysis/handoffs/round-001-disassembly.md. No redirect leads were consumed.

Reviewed ALL current classified source: 13,055 code bytes (5,411 source regions),
31,179 Data bytes (26 regions), 6,771 Text bytes (337 fragments), and 131,072 CHR
bytes (one region). All 517 unknown intervals received local physical-boundary
and uncertainty notes. No remaining readability ranges. review.json retains all
6,292 original scaffold entries and adds 327 reviewed grouped routine/block units.
Source was assessed directly using the complete classified instruction inventory,
then grouped by coherent behavior rather than treating instruction-sized regions
as separate routines. Existing map labels/evidence and frozen before/ are preserved.

Naming covers audio channels/envelopes/commands, menu/state/cursor fields, PPU
queue/text/display script state, save/balance fields, parallel object/racer arrays,
physics fractions, mapper shadows, PPU/APU/controller registers, and scoped arithmetic
work bytes. Context-resolved calls/branches use routine/condition labels; bank-local
lookup equates retain physical identity. Text fragments have literal-content labels.
Light source prose covers algorithms, consumers, side effects, input/output contracts,
formats, bank assumptions and partial/unknown continuations. Branch suffixes preserve
mechanical conditions where a more specific game meaning is unresolved.

Examples in source/game.asm:
- MusicFetchEnvelopeStep: line 922.
- InlineDispatch: line 26933.
- ComparePriceWithBalance: line 9763.
- RaceRasterLoop: line 13200.
- PlayerThrottle: line 22053.
- ProduceDisplayScript: line 27638.
- ReadDialogueToken: line 33473.
- CopyInlineObjectFields: line 37472.
- Divide16By8: line 37735.
- ResetVectorEntry: line 38652.

Generic-data review reused phase-one exact-boundary/reference/conflict inspection;
no new format or unused-space claim was invented. Literal text is not extended
across commands. CHR tile format is explained without assigning individual assets.
Semantic limitations and redirect opportunities are in uncertainties.md and
../analysis/handoffs/round-001-commentary.md. R1-D01..D05 remain available;
R1-C01 is the newly isolated inline-object-field opportunity.

Verification: fresh final source rebuild is byte-identical, ROM SHA256 unchanged
and source SHA256 80c19f663ca0871e129fbe5a3a92f648f1d74df49c2f42f824a80f84000ca28f.
verification.json records the result. reading-after.asm was refreshed after the
last source edit. Baseline map/state hashes still match manifest.json. Earlier
first-build duplicate table/routine name was corrected while retaining the original
table label; final rebuild passes. Final editorial_audit remains pending by contract;
no final audit, archive, deletion, publication or toolkit changes occurred.

Disk/storage check completed at handoff; ample free space, no cleanup required.
