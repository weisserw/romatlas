# Investigation ledger

The [final closure review](redirect/r4-close/handoff.md) summarizes the surviving conclusions. Earlier pass records below retain their original checkpoint context.


## Disassembly pass 1 — structural classification complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Checkpoint map](../maps/pass-001.json) matches the saved internal store at handoff. [Verification](pass-001-verification.json) confirms byte-identical ca65 rebuild, with map SHA-256 14f97bb5e4de7e1f3dab9139aab4f979dad2e3875d7d3c06af75acb337fe1d6e. [Baseline](baseline-verification.json) was verified separately. Internal map.validate and checkpoint validation passed. All 460 nonoverlapping regions carry structural evidence. Full source commentary and final review remain pending.

Bank | Code | Non-code | Classified | Unknown
---|---:|---:|---:|---:
Header | 0 | 16 | 16 | 0
PRG 00 | 0 | 8192 | 8192 | 0
PRG 01 | 0 | 8192 | 8192 | 0
PRG 02 | 0 | 8192 | 8192 | 0
PRG 03 | 0 | 8192 | 8192 | 0
PRG 04 | 395 | 7797 | 8192 | 0
PRG 05 | 511 | 7681 | 8192 | 0
PRG 06 | 0 | 8192 | 8192 | 0
PRG 07 | 0 | 8192 | 8192 | 0
PRG 08 | 0 | 8192 | 8192 | 0
PRG 09 | 0 | 8192 | 8192 | 0
PRG 10 | 0 | 8192 | 8192 | 0
PRG 11 | 0 | 8192 | 8192 | 0
PRG 12 | 0 | 8192 | 8192 | 0
PRG 13 | 0 | 8192 | 8192 | 0
PRG 14 | 4562 | 3630 | 8192 | 0
PRG 15 | 6495 | 1697 | 8192 | 0
CHR 00 | 0 | 8192 | 8192 | 0
CHR 01 | 0 | 8192 | 8192 | 0
CHR 02 | 0 | 8192 | 8192 | 0
CHR 03 | 0 | 8192 | 8192 | 0
CHR 04 | 0 | 8192 | 8192 | 0
CHR 05 | 0 | 8192 | 8192 | 0
CHR 06 | 0 | 8192 | 8192 | 0
CHR 07 | 0 | 8192 | 8192 | 0
CHR 08 | 0 | 8192 | 8192 | 0
CHR 09 | 0 | 8192 | 8192 | 0
CHR 10 | 0 | 8192 | 8192 | 0
CHR 11 | 0 | 8192 | 8192 | 0
CHR 12 | 0 | 8192 | 8192 | 0
CHR 13 | 0 | 8192 | 8192 | 0
CHR 14 | 0 | 8192 | 8192 | 0
CHR 15 | 0 | 8192 | 8192 | 0
Total | 11963 | 250197 | 262160 | 0

{'Data': 118613, 'Code': 11963, 'Text': 512, 'Image': 131072}

[Scenarios](scenarios.json) and [coverage log](pass1/classification.log) record 2,846 distinct opcode starts covering 6,114 code bytes. Of those, 5,706 bytes were observed without edits, 408 more only after edits. The remaining 5,849 code bytes are static. Context histories in pass1/*.json preserve effective slot identities. Frame sampling is discontinuous, with zero retained detail and zero dropped aggregates. The main process ended before the loss branch, which was rerun separately from the clean saved snapshot with [loss.py](pass1/loss.py). The initial [route](pass1/run.py) and [additional routes](pass1/extra.py) document exact timing. Use new snapshot output paths on replay.

No incoming leads. No residual unknowns. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Editorial work remains separate from the structural result.

### Disassembly evidence and unresolved scope

- **P1-static, verified.** [Discovery](pass1/discover.json) records 80 candidates with no diagnostics or budget exhaustion. The bounded [local flow walk](pass1/flow.py) uses the configured toolkit's opcode table, adds observed entries and checks each instruction for collisions. Reset starts at $E000 under [0,1,14,15]. MMC3 bit 6 is set by the $47 write at $E03D and maintained by $40–$47 selectors. Bank 14 is then at $8000, 15 stays at $E000. $E102/$E137/$E140 call bank 4 at $A000 or $A04B, and $E298 transfers to bank 5 at $A000 after explicit R7 selections. Other switch slots are left null in static views. No conflicting opcode starts. Calls and local continuations agree with neighboring return, stack, field and register contracts. The indirect jump at $E367 uses the reset vector.
- **P1-dispatch, verified.** $8FBD and $912F push high/low then return. Nonzero indices 1–15 read base-minus-one arrays. The resulting handlers from $9256 to $964F share $69DF actor selection, $77 record accesses, position adjustments, timers, conditional returns and common exits. Zero bypasses this dispatch. Parallel accessor contracts at $8206, $8264, $835D, $8366, $8492 and $8F95 share the pointer helpers and field offsets of adjacent routines. $E5BA sequences four CHR registers and $EB5C calls the adjacent sound helper before setting channel flags. No natural caller claim for isolated routines.
- **P1-data, verified.** [Classification definitions](pass1/classify.py) record boundaries and consumers per region. [Inspection](pass1/scan.py) plus physical sampling at 512-byte intervals and long legal runs checked data banks and code gaps. In particular $A723 in bank 4 interrupts the screen data with a coherent PPU, polling and selection routine. Elsewhere long apparently legal stretches in 0–2 and 6–7 traverse repeating tile or cell values. Repeated plane masks, copied nametables, music command patterns, DMC descriptors and regular zero runs support the non-code decisions. Bank 3 has repetitive plane patterns without a known consumer. Broad data labels identify principal content only. Internal field boundaries, resource use and free-space intent remain uncertain. No further reachability claim for the alternate menu or other isolated static routines. Reopen if conflicting execution or structure emerges.
- **P1-gameplay, verified.** See [gameplay research](gameplay.md), [progression checklist](scenarios.json) and [clean snapshot](pass1/floor.snap). $E184 loads split seconds. $E191 tests the two-byte countdown before $38. Separate artificial branches establish both terminal screens and return to the status map. Normal gameplay includes a distinct floor, encounter, map switching and both action buttons. Exhaustive interactions and uninterrupted survival remain untested.

### Round 1 commentary evidence

The calls at [TitleScreen](../commentary/source/game.asm#L41) and [AlternateMenu](../commentary/source/game.asm#L233) set X to two. [LoadScreen](../commentary/source/game.asm#L4225) doubles the selector for the pointer array. The [directory](../commentary/source/game.asm#L4337) contains $A323, zero, $A7AF. Thus PRG bank 4 physical [33587, 34611) is an image at index zero, and both callers actually use [34751, 35775) at index two. This corrects the implication of the first map label without changing image boundaries, code identity or bank views. Normal entry to the alternate selector remains unknown. No structural redirect candidate followed.

[Final review](../commentary/review.json) includes the one-based movement dispatch, actor fields, PPU queue ownership, displaced voice stores and all mixed resource banks. See [limits](../commentary/uncertainties.md) and [audit](commentary-audit.json).

### Round 1 redirect

[Static checks and combined correction proposal](redirect/r1-consumers/handoff.md) cover screen and palette call paths, banked data references, direct edges and RTS selectors. Exact unknown complement empty. [R1-consumers](leads.json) awaits disassembly review.

### Disassembly pass 2 — R1-consumers verified

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Pass-002](../maps/pass-002.json) supersedes pass-001. [Verification](pass-002-verification.json) confirms a byte-identical rebuild after internal and exported map validation. Map SHA-256 f94823b8e839e2c8d0fe376c9e0215ed5f30b625a2231b5d636abb240b3e398b. All 460 regions retain evidence, provenance, IDs, views and bounds. Sorted physical intervals have no gaps or overlaps.

Bank | Code | Non-code | Classified | Unknown
---|---:|---:|---:|---:
Header | 0 | 16 | 16 | 0
PRG 00–03, 06–13 and CHR 00–15, each | 0 | 8192 | 8192 | 0
PRG 04 | 395 | 7797 | 8192 | 0
PRG 05 | 511 | 7681 | 8192 | 0
PRG 14 | 4562 | 3630 | 8192 | 0
PRG 15 | 6495 | 1697 | 8192 | 0
Total | 11963 | 250197 | 262160 | 0

[Independent ROM checks and edits](pass2/correct.py) verified the [seven static corrections](redirect/r1-consumers/handoff.md) against pass-001 and generated assembly. Bank 4 $A007/$A72A select image two, while $A015 supplies its own 18-byte raster. Image zero has no established caller. Bank 12 endings use Y saved and restored into X. Bank 14 $8087 supplies the house palette through two row commands. Starting scroll and limit words follow the CHR base. Two image labels and seven evidence fields changed, zero new bytes. [Lead history](leads.json) records the result. Reopen only with conflicting evidence or a new selector path.

Reused [progression evidence](scenarios.json) through stairs, encounter, status and both edited endings. No new runtime question warranted replay. Observed code remains 6,114 bytes (5,706 natural and 408 additional artificial), 5,849 static. Structural classification complete. Hand off [fresh source](../generated/pass-002/game.asm) to commentary for full review and renewed audit. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Disassembly pass 3 — R2-resources verified

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Pass-003](../maps/pass-003.json) SHA-256 16949ca5b550a4128ad9acfef70e87a22a1ac1a980e08b02761db07595436f16. Internal validation, exported map validation and [byte-identical verification](pass-003-verification.json) passed. All 514 regions have evidence and cover [0,262160) without gaps or overlap. Zero new classified bytes. The 389 code regions and their views are unchanged.

Bank | Code | Non-code | Classified | Unknown
---|---:|---:|---:|---:
Header | 0 | 16 | 16 | 0
PRG 00–03, 06–13 and CHR 00–15, each | 0 | 8192 | 8192 | 0
PRG 04 | 395 | 7797 | 8192 | 0
PRG 05 | 511 | 7681 | 8192 | 0
PRG 14 | 4562 | 3630 | 8192 | 0
PRG 15 | 6495 | 1697 | 8192 | 0
Total | 11963 | 250197 | 262160 | 0

[Lead history](leads.json) and [independent checks](pass3/refine.py) confirm the [redirect findings](redirect/r2-audio/handoff.md). [Edit ledger](pass3/result.txt) gives old ID, new ID, physical start, exclusive end and label. Static only. MMC3 slots [14,b,*,15] for data at $A000 and [14,*,13,15] for DMC. The original 14 regions became 68. The old uniform stride fails at the first change of actor. The loader consumes three fields plus 2×4, 2×5 or 2×6 tiles. All 27 lists and 227 frames agree with the resulting 11/13/15-byte strides and 12 pose masks match the same dimensions.

Tile and color page copies and half-column lookup agree on 40 packed pairs. The two 112-word directories yield 112 direction rows and 26 distinct pair rows after remapping $C000+ through the next data bank. Intervening constant runs remain separate. Counted events delimit five songs with 19 streams. Seven instrument pointers precede their templates. Nine further template-shaped records have unknown selection. Start and length shifts predict DMC spans [106512,107153), [107152,110369), [110352,114433). No disjoint sample or playback claim. Reopen only on contrary evidence or new references to unexplained patterns or selectors.

Reused [scenarios](scenarios.json) covering the house, stairs, pursuit, controls, status and both artificial endings. No separate stage or boss path identified. No new execution question justified replay. Observed code 6,114 bytes (5,706 natural and 408 additional artificial), remaining 5,849 static. Structural classification complete. Hand off [generated source](../generated/pass-003/game.asm) for full commentary refresh, including the stale eleven-byte statement at line 1568 in the pass-002 commentary. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Disassembly pass 4 — R3-storage verified

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Pass-004](../maps/pass-004.json) SHA-256 f0cb3d38a48bf924bbc042483ed5a45dda8f1da4eebd681560ee390d93505450. Internal and exported validation passed, [checkpoint rebuild](pass-004-verification.json) byte-identical. All 517 regions have evidence, with no overlap or gaps. All 389 code regions and views unchanged. Structural classification complete, zero newly classified bytes.

Bank | Code | Non-code | Classified | Unknown
---|---:|---:|---:|---:
Header | 0 | 16 | 16 | 0
PRG 00–03, 06–13 and CHR 00–15, each | 0 | 8192 | 8192 | 0
PRG 04 | 395 | 7797 | 8192 | 0
PRG 05 | 511 | 7681 | 8192 | 0
PRG 14 | 4562 | 3630 | 8192 | 0
PRG 15 | 6495 | 1697 | 8192 | 0
Total | 11963 | 250197 | 262160 | 0

[Independent review](pass4/storage.py) confirms [R3-storage](redirect/r3-review/handoff.md). [Ledger](pass4/result.txt) lists region ID, PRG bank, conditional CPU address under [14,b,*,15], half-open PRG and CHR file ranges, and starting byte within tile. Nine spans match at +131072 over 41863 bytes. Five begin inside tiles. Keep the original neighboring record and bank bounds because equality can extend across them. Neither transmission direction nor active graphics use follows.

Three LDY/JSR pairs select Y=0,5,10 for pickup, deployment and hit at $EBD4, the actual routine entry in bank 15. $EC4B start and size words partition nominal storage in [14,*,13,15] at 106512, 107156, 110372 and 114453. A 251-byte zero suffix follows through 114704. The shifted registers predict overlaps of 1 and 17 bytes and omit 20 final nonzero bytes. Actual playback and suffix purpose unresolved. All refinements Static. [Lead history](leads.json) records reopening criteria.

Reused [scenarios](scenarios.json) through stairs, pursuit, trap controls, status and both artificial endings. No separate stages or boss identified. Replay would not distinguish nominal storage from DMA. Observed code remains 6114 bytes (5706 natural, 408 additional artificial), 5849 static. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Hand off [pass-004 source](../generated/pass-004/game.asm) for full commentary and audit. Refresh nine pattern explanations, SampleDirectory and the four regions replacing DeltaSamples. Preserve round 3 review.


### Redirect 004 complete on pass-004

[Closure review](redirect/r4-close/handoff.md) checked the accepted storage changes against the audited listing and current internal coverage. All 14 expected Static data records accounted for, 389 unchanged code regions. 262160 classified, 11963 code, 250197 non-code, unknown []. No new bytes, edits to classification, gameplay retries or ready leads. Storage and programmed reads remain distinct. No new access path for duplicated patterns, additional templates or alternate menu. [Checks](redirect/r4-close/result.txt) confirm checkpoint and source identity. No toolkit issues found.
