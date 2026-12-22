# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Interpretation after R1

Source references are in [game.asm](source/game.asm). Script operation names come from the split handler tables. Data flow follows straight-line register and expression-stack operations. Branch labels reset expression tracking at joins. Calls into unresolved slots, effects of indirect arguments, and application roles of some scratch fields remain uncertain. The word and byte views of a location can serve different callers. Register names describe a common use, particularly in the arithmetic and rendering helpers. Overlay visibility under another MMC5 mapping is unproven.

[R1 evidence](../analysis/redirect/r1/results.md) uses C1 line numbers. The names below locate the corresponding final source.

* PackedOverlaySelectors and GridOverlaySelectors together with the saved-index call in Overlay1UpdateHandlerIndexFrame1 account for all 45 local handler words. Grid pair 13 enters PRG 14 directly. The matching index sets establish the interpreted prefixes, without proving natural use of each selector or excluding other indirect paths.
* ChooseDrawLimit calls FindHighestMaskedNode when entered from PRG 9 with PRG 1 retained. Grid paths in PRG 13 and temporary PRG 20 reach CopyGridArguments and QueryWithSavedMode with PRG 10 retained. This does not assign a universal lower bank to PRG 20. The byte used as handlerIndex also serves as a flag after sprite copying in PRG 17.
* CheckAllRecordsEmpty tests exact zero across 46 status bytes. State 3 with bit 7 of displayFlags clear selects the dawn sequence. Forcing its last call reached the copyright display and script self-loop after the save lock. The complete credits, natural ending conditions, ownership interpretation and battle-ready state are unconfirmed.
* Surveyed interstitial pools using D1's format and cross-bank comparison, native operands, script control flow and printable runs. Recognizable strings, handler words, pattern blocks and masks have dedicated notes. Neighboring fields in campaign banks, music event and instrument boundaries, compressed-looking patterns and exact uses of CHR blocks are uncertain. Remaining jumps and returns beyond ordinary script paths are described as byte forms only.
