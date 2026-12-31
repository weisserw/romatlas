# Pass 002 commentary

All current source reviewed. The 1,892 entries cover 1,569 code regions (56,752 bytes, 26,437 instruction starts including 25,653 in banks 23–31 and 784 in fourteen lower-bank scanners), 322 classified non-code regions (467,551 bytes including header, data, text, padding and CHR) and one documented unknown byte. The inventory has 3,386 reviewed unit records, including routine portions separated by provenance boundaries. No readability ranges deferred.

## Carry and revisions

Map and state both changed from 005540cec9e45d54187c0612c508b54c6033706104c2794bc1bc9bee331477a7 to a2a6b6c61da093bfb9d6514ebd0fd1e3ca6a84f25a2ea3ec48e0517623f2677f. Preserved [round 1](../analysis/round-1/commentary/) in full before preparing. [Physical checks](../analysis/carry2.py) confirmed identical underlying bytes, prior classified boundaries, CPU views, bank contexts, instruction operands and lengths. Reused the prior physical notes and names, replaced obsolete gap notes, rebuilt source references and rechecked consumers across the new boundaries. The pass introduced 16,071 new starts. The listing gives 714 explicit word entries and 144 split-plane bytes, with unsupported destinations retained literally.

[Reading copy](reading-after.asm) checks and subsequent repairs covered the longest logic stretches, aliases for temporary fields, switched service calls, coordinate carry and terrain comparisons. Selected paths follow.

- [Actor dispatch](reading-after.asm#L9020) restores the bank, pointer and cursor. [RAM setup](reading-after.asm#L21738) supplies the indirect JMP and high byte. The caller supplies the low byte for the [bank 24 command words](reading-after.asm#L12031) or [bank 27 coordinate pairs](reading-after.asm#L24161). [Terrain tests](reading-after.asm#L11610) explain height masks, equal comparisons returning carry set, page crossings and failed steps through line 11812.
- [Room rows](reading-after.asm#L19779) through line 20200 trace the run directory, triple substitution, literal and repeat counts, paired and compact cells, then the five-byte definition, terrain field and palette. [Indexed travel lookup](reading-after.asm#L37767) skips whole encoded runs to obtain a single column.
- [Sprite ordering](reading-after.asm#L12220) uses the reset index, [24 words](reading-after.asm#L12453) and opposing byte cursors. [Shape commands](reading-after.asm#L23965) use carry in the descending tile and reflected runs.
- [Event processing](reading-after.asm#L28589) proceeds from each saved stream cursor to grid changes, split handlers and [destination mapping](reading-after.asm#L28976). [Voice parsing](reading-after.asm#L44325) connects the raw event to the [command planes](reading-after.asm#L44919), [repeat state](reading-after.asm#L44740) and single-level stream return.

[Pre-redirect verification](../analysis/commentary-2-verification.json) rebuilt byte-identically with ROM SHA-256 2f13832fb970600412863df1fa414e85a70c0cedf40986a4e788e9160e39e705. Refreshed the reading copy immediately after verification. The symbol scan and scaffold location checks passed. Free disk 19 GiB, workspace scratch 8 KiB. [Remaining questions](uncertainties.md) include the [isolated byte](reading-after.asm#L15647) at physical $33527. No classification change.

The reviewed source and local assets are authoritative. Local pass-specific authoring references include analysis/notes2, names2, data2, scopes2.py, callbanks2.py, tables2.py, add2.py and render2.py alongside the round 1 materials. For a changed map preserve this entire commentary before preparing and recheck the physical and bank dependencies before carrying annotations.

## Final editorial acceptance

Reused the full review on the unchanged pass-002 baseline. Rechecked the inventory and 6,454 symbol definitions including suffixes. No address-derived names found. The corrected start count includes all fourteen replicated scanners. The earlier word count covers dispatch work before the eight additional scene directory words.

[Redirect 2](../analysis/redirect/r2/README.md) clarified the [defeat gates](reading-after.asm#L15617), room-indexed flags here and during pickup, and the countdown used at the progress cap. The traced store returns before the unresolved byte. Follow the [terminal check](reading-after.asm#L41605) to [script six](reading-after.asm#L42707), the [scene directory](reading-after.asm#L2970) and [page loop](reading-after.asm#L24737). The interpreter uses a count and absolute cursor before transferring to the final scene. The shortened artificial run confirms [THE END](reading-after.asm#L42757). Normal progression remains unverified.

[Verification](../analysis/commentary-2-final-verification.json) and [editorial audit](audit.json) passed with byte-identical rebuilds and a refreshed reading copy. Checked the new paths in that copy. All 1,892 entries and 3,386 units reviewed. No deferred source ranges. Classification remains incomplete at file $33527. Final manual edits supersede the authoring scripts.
