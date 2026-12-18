# Disassembly progress

**Final status — whole-ROM classification and commentary complete on pass-004.** See the [terminal handoff](#terminal-handoff) and the [closure review](redirect/r4-close/handoff.md). Earlier entries record each phase at the time it ran.

## Round 1 — disassembly in progress

Input is the initialized workspace (SHA-256 in workspace.json), no checkpoint or leads yet. Output and verification pending.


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

See [investigation](investigation.md#disassembly-evidence-and-unresolved-scope) for bank selection, RTS dispatch, static contracts and data checks. Next phase should review all [current source](../generated/pass-001/game.asm), including the alternate menu and actor dispatch. Some broad data banks have unresolved subdivisions and the extra menu's normal reachability remains unknown.

## Round 1 — commentary in progress

Input pass-001 verified, no pending lead IDs. Review the full classified source. Output and verification pending.

### Round 1 commentary handoff

Pass-001 → [maintained source](../commentary/source/game.asm), [symbols](../commentary/source/symbols.inc) and [refreshed reading copy](../commentary/reading-after.asm). All 460 regions and 587 review fragments accepted, including all 389 code regions. [Final audit](commentary-audit.json) rebuilt byte-identically. Frozen state and map compare equal. No pending ranges or structural [leads](leads.json). Classification unchanged at 262,160 / 262,160 (100%), zero unknown bytes.

[Investigation](investigation.md#round-1-commentary-evidence) corrects which image the title uses. Remaining semantic limits include alternate-menu reachability, special-cell meanings and mixed-bank subdivisions. No new gameplay claims. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 — redirect in progress

Input pass-001 and audited round 1 commentary. Zero residual bytes and no incoming lead IDs. Check the title image discrepancy and any supported continuations.

### Round 1 redirect handoff

Input pass-001 and audited commentary round 1. No incoming leads. [R1-consumers](redirect/r1-consumers/handoff.md) is [ready](leads.json) for disassembly. Comparing directory words and queued palette sources independently exposed incorrect HousePalette evidence, misleading title labels and imprecise ending register citations. No classification change proposed or accepted. Internal coverage remains 262,160/262,160 with zero residuals, prior bank and execution totals unchanged. [Toolkit](toolkit-issues.md) — no toolkit issues found.

## Round 2 — disassembly in progress

Input pass-001 plus R1-consumers. Recheck the seven map citations and labels, preserve round 1 review history.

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

## Round 2 — commentary in progress

Input pass-002, R1-consumers accepted, no pending leads. Carry forward round 1 credit and audit current source.

### Round 2 commentary handoff

[Pass-002 review](../commentary/progress.md) complete across 262,160 bytes, 460 regions and 587 fragments. Preserved [round 1](round-1/commentary/) and reconciled all seven R1-consumers changes. [Editorial audit](pass2/commentary-audit.json) and fresh byte-identical verification passed. [Reading copy](../commentary/reading-after.asm) refreshed. No deferred source or new leads. [Uncertainties](../commentary/uncertainties.md) concern callers, game meanings and untested natural paths. Structural counts unchanged, zero unknown bytes. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 — redirect in progress

Input pass-002 and audited round 2 source. Verify disposition of R1-consumers, zero unknown bytes, no incoming ready leads.

### Round 2 redirect handoff

[Pass-002](../maps/pass-002.json) and [round 2 audit](pass2/commentary-audit.json) unchanged. [Results](redirect/r2-audio/result.txt) confirm R1-consumers verified, no reopening. ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). No changes to accepted bytes or execution evidence. [R2-resources](redirect/r2-audio/handoff.md) is [ready](leads.json) for independent disassembly review. Actor frame strides are 11/13/15 bytes. Five songs, scroll pairs, pursuit rows and associated data have consumer-backed boundaries. DMC read windows overlap. [Prior scenarios](scenarios.json) reused. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 — disassembly in progress

Input pass-002, R2-resources ready for independent checks. Preserve the audited commentary history.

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

## Round 3 — commentary in progress

Input pass-003, R2-resources verified. Refresh the 68 changed regions and affected code explanations, preserve prior reviews.

### Round 3 commentary handoff

[Pass-003 commentary](../commentary/progress.md) complete across 262,160 bytes, 514 regions and 641 reviewed fragments. Preserved [round 2](round-2/commentary/) and reconciled the 68 R2-resources records and consumers, including 11/13/15-byte frame strides. [Editorial audit](pass3/commentary-audit.json) and fresh byte-identical rebuild passed. [Reading copy](../commentary/reading-after.asm) refreshed. No deferred source or new structural questions. [Open meanings](../commentary/uncertainties.md) include selectors, patterns and actual DMC playback. Classification unchanged with zero unknown bytes. [Toolkit report](toolkit-issues.md) — no toolkit issue found.

## Round 3 — redirect in progress

Input pass-003 and audited round 3 commentary. Confirm R2-resources disposition and assess remaining questions. No ready leads on entry.

### Round 3 redirect handoff

[Pass-003](../maps/pass-003.json) matches current and internal state. [Checks](redirect/r3-review/verified.txt) confirm 68 R2 changes, audited source and unchanged code. ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). [R3-storage](redirect/r3-review/handoff.md) is [ready](leads.json). Cross-space comparison proves nine mixed PRG spans match CHR at +131072 across 41863 bytes. Nominal DMC endpoints meet a 251-byte zero suffix independently of overlapping rounded reads. No new classified bytes or execution claims. [Prior milestones](scenarios.json) reused. [Toolkit report](toolkit-issues.md) — no toolkit issue found.

## Round 4 — disassembly in progress

Input pass-003, R3-storage pending independent verification of matching PRG and CHR spans and nominal DMC boundaries.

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

## Round 4 — commentary in progress

Input pass-004 and verified R3-storage. Update resource commentary and review against the new frozen baseline.

### Round 4 commentary handoff

[Pass-004 commentary](../commentary/progress.md) includes the nine PRG matches and the sample storage split. [Audit](../commentary/audit.json) passed 517 regions and 644 fragments, with fresh byte-identical verification and [current reading copy](../commentary/reading-after.asm). Coordinator checked the review partition against all code ranges, evidence against the internal state, and both inputs against the checkpoint. No new leads.

## Round 4 — redirect in progress

Input pass-004 and audited round 4 source. R3-storage verified, no incoming ready leads.


### Redirect 004 complete on pass-004

[Closure review](redirect/r4-close/handoff.md) checked the accepted storage changes against the audited listing and current internal coverage. All 14 expected Static data records accounted for, 389 unchanged code regions. 262160 classified, 11963 code, 250197 non-code, unknown []. No new bytes, edits to classification, gameplay retries or ready leads. Storage and programmed reads remain distinct. No new access path for duplicated patterns, additional templates or alternate menu. [Checks](redirect/r4-close/result.txt) confirm checkpoint and source identity. No toolkit issues found.

## Terminal handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Round 4 closes on [pass-004](../maps/pass-004.json), map SHA-256 f0cb3d38a48bf924bbc042483ed5a45dda8f1da4eebd681560ee390d93505450. [Current portable map](../maps/current.json), internal state and frozen commentary inputs match. The 517 annotated regions partition the complete file, including the header. There are 11,963 code bytes and 250,197 non-code bytes. [Bank totals and storage results](pass4/handoff.md) and [checkpoint verification](pass-004-verification.json) apply unchanged.

All three [leads](leads.json) were verified in sequence. [R1-consumers](redirect/r1-consumers/handoff.md) corrected screen, palette and ending citations in pass-002. [R2-resources](redirect/r2-audio/handoff.md) resolved frame sizes and separated scrolling, pursuit and music structures in pass-003. [R3-storage](redirect/r3-review/handoff.md) documented PRG and CHR matches and partitioned nominal sample storage in pass-004. [Redirect 004](redirect/r4-close/handoff.md) produced no new leads.

Final coordinator checks passed both configured store and portable map validators, matched the reviewed evidence against each region and checked contiguous unit coverage of every code region. The [editorial audit](../commentary/audit.json) and [fresh rebuild](../commentary/verification.json) passed with 644 reviewed fragments, no pending review and original SHA-256 1f63803fc6d5f90cdd931a0d0f00a7fd12a131d9d73b96eea50dc61a78358472. The [reading copy](../commentary/reading-after.asm) matches the expanded [maintained source](../commentary/source/game.asm) and [symbols](../commentary/source/symbols.inc).

[Gameplay](gameplay.md) and [scenarios](scenarios.json) support 5,706 code bytes observed in ordinary play and 408 additional bytes with RAM edits. The other 5,849 bytes have static support. Both ending routes required edits. [Open meanings](../commentary/uncertainties.md) include alternate menu access, how duplicated patterns were used and actual playback length. No toolkit issues found in the [report](toolkit-issues.md).

[Document options](../archive-options.json) preserve the additional research plans, handoffs and earlier review conclusions. Only duplicate phase instructions from preserved round trees are omitted. No archive, publication or cleanup was performed.
