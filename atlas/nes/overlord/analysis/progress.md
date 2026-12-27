# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly in progress

Input initialized workspace, no prior checkpoint or leads. Baseline pending.

Round 1 baseline verified byte-identical (baseline-verification.json). Internal
title, credit and menu evidence identifies Overlord. Empty initial store loaded.
No incoming leads. Natural gameplay sampling and static graph review in progress.

## Round 1 disassembly — pass-001 (incomplete)

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

Code 48875, data including header and text 213280. Header 16/16.
Counts below use physical 8 KiB PRG banks starting at file offset $10.

|Bank|Classified|Unknown|
|---:|---:|---:|
|0|8192|0|
|1|8192|0|
|2|8192|0|
|3|8192|0|
|4|8192|0|
|5|8192|0|
|6|8192|0|
|7|8192|0|
|8|8192|0|
|9|8192|0|
|10|8192|0|
|11|8192|0|
|12|8192|0|
|13|8192|0|
|14|8192|0|
|15|8192|0|
|16|8192|0|
|17|8192|0|
|18|8192|0|
|19|8192|0|
|20|8192|0|
|21|8192|0|
|22|8192|0|
|23|8191|1|
|24|8192|0|
|25|8192|0|
|26|8192|0|
|27|8192|0|
|28|8191|1|
|29|8191|1|
|30|8191|1|
|31|8191|1|

No incoming leads. [Scenarios](scenarios.json) and [coverage](../traces/r1cov.json)
record normal and artificial branches. Timed startup, campaign selection,
planet and shipyard UI produced 4,084 sampled sites. Forced victory, loss
and battle raised the total to 7,202 including RAM. Capacity zero intentionally
discards detail. [Summary](../traces/r1summary.json) reports no aggregate loss.
Natural ROM sites are isolated in [r1natural.json](../traces/r1natural.json).
Logs combine branch aggregates, never infer temporal edges across restores.

Static evidence in [rflow.py](rflow.py), [raudit.py](raudit.py) and
[rmap.py](rmap.py). Mixed paths have Static provenance. No reachability
inferred for unobserved routines. [Pass verification](pass-001-verification.json)
confirms byte-identical export and build after map.validate, save and export.
[Toolkit issues](toolkit-issues.md) has one nonblocking missing feature, NES-1,
no suspected or confirmed bugs.

Five unresolved single bytes, file hex 2F029, 383C6, 3A584, 3DF91, 3F3F8.
All are isolated $60 after JMP or RTS. Check tail-call contracts, hidden entries
and repeated epilogue or alignment conventions in redirect. No direct edge or
sampled fetch found. Neither mere decoding nor adjacent returns settle these.

### Handoff

See [structural review](investigation.md) and [game notes](gameplay.md).
Next phase can use generated/pass-001/game.asm, maps/pass-001.json and
analysis/state.json. Focus redirect on the five isolated bytes and
independent checks of generic data and the BIT alternatives. Ordinary play
and artificial state visits now sample the principal systems, with no
identified remaining progression shortcut targeting these particular bytes.

## Round 1 — commentary in progress

Input pass-001 verified, no formal lead IDs produced or consumed by disassembly. Five isolated bytes pending redirect.

## Round 1 — commentary handoff for pass-001

Current source reviewed for all 384 entries and 1,027 units, including the header, all 32 physical PRG banks and uncertainty notes on all five isolated bytes. See [commentary progress](../commentary/progress.md), [uncertainties](../commentary/uncertainties.md) and [fresh verification](../commentary/round-1-verification.json). Rebuild byte-identical, reading copy refreshed, state and map unchanged. No deferred classified ranges or new toolkit findings. No formal leads consumed or produced. Redirect should test the five isolated $60 bytes and inspect any independent evidence of alternative entries. Whole-ROM classification and final editorial acceptance remain open.

## Round 1 — redirect in progress

Input pass-001, reviewed source e835027b, no incoming formal leads.

## Round 1 redirect handoff

Pass-001 1ccec6f5, source e835027b. No incoming leads. Seven ready static refinements in [leads](leads.json), r1-berth, r1-shop, r1-class-pages, r1-details, r1-battle-pages, r1-colors, r1-sprite-entry. New banked transfer proofs, palette matches and secondary contract in [review](redirect/r1-exits/review.md). Zero net bytes proposed or accepted, 262155/262160 classified, five residual single bytes as above. Preserve code inside transfer spans. No emulator changes, verification remains pass-001 and commentary round 1. No new toolkit findings, NES-1 unchanged.

## Round 2 — disassembly in progress

Input pass-001 and seven ready r1-exits leads listed above. Preserve round 1 evidence.

## Round 2 disassembly handoff — pass-002 (incomplete)

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

[Verification](pass-002-verification.json) confirms byte-identical rebuild after map.validate, save and export. [Pass-002 map](../maps/pass-002.json) 4318cd33 matches state and current map. [Generated source](../generated/pass-002/game.asm) f8d7620c. All 397 mapped regions have evidence. Physical classifications and all code boundaries and views compare equal to pass-001. Zero new classified bytes. Static refinements below use [lead recipes](leads.json), [independent checks](r2verify.py) and [consumer lines in round 1](redirect/r1-exits/review.md). No new reachability claims.

* r1-berth verified. Nine words cover nine 32-byte labels in permuted order. Four row writes consume consecutive groups of eight tiles. No wider selector domain claimed.
* r1-shop verified. Equipment wraps at six. Six pattern spans of $600 and six row spans of $160 follow from the page uploader, twenty columns by sixteen rows and 32 attributes. Each $20 gap is zero and excluded.
* r1-class-pages verified. Campaign row limits include all eleven classes. The two page lists and planet $9E cover $8000–AFFF in selection 8. Upload alone leaves actual display uncertain.
* r1-details verified. Selection 2 indexed loops write 144, 96 and 192 bytes to PPU $1F70, $1E90 and $1E30. Two preceding zeros excluded.
* r1-battle-pages verified. Home layouts 16 and 17 feed battle source records selecting $A900 in selection 4. Four steps of four pages include code near the end. Excluded the preceding 33 zeros.
* r1-colors verified. Fixed $F570 exactly combines two eight-byte palette halves in a bounded gap. Binding to any one screen unresolved.
* r1-sprite-entry verified. Fixed $D935 matches the start of the two-page hide loop. X=4 preserves slot zero for the split, four increments end after 63 stores per page, and no intervening flag dependency requires BIT. Secondary entry inferred with no established caller. Primary BIT retained.

All seven static claims resolved. Reopen on conflicting evidence. Retain the [prior exit analysis](redirect/r1-exits/review.md) for $2F029, $383C6, $3A584, $3DF91, $3F3F8. Neither the copy loops nor alternate sprite entry supplies an independent target, data consumer or distinguishing exit convention for these isolated $60 bytes. Reused [scenarios](scenarios.json) including final campaign, artificial battle and both outcomes. Other opponents share dispatch and there is no separate identified boss or new shortcut. Unchanged 4,084 sampled natural sites, 7,202 combined including RAM. No new gameplay runs or patches. [Toolkit report](toolkit-issues.md) retains NES-1, one nonblocking missing feature for battery RAM writes, no suspected or confirmed bugs.

Physical 8 KiB PRG banks. Data includes text. Header separate.

|Bank|Code|Data|Classified|Unknown|
|---:|---:|---:|---:|---:|
|Header|0|16|16|0|
|0|12|8180|8192|0|
|1|2829|5363|8192|0|
|2|253|7939|8192|0|
|3|1074|7118|8192|0|
|4|373|7819|8192|0|
|5|206|7986|8192|0|
|6|216|7976|8192|0|
|7|137|8055|8192|0|
|8|0|8192|8192|0|
|9|1338|6854|8192|0|
|10|0|8192|8192|0|
|11|845|7347|8192|0|
|12|0|8192|8192|0|
|13|64|8128|8192|0|
|14|223|7969|8192|0|
|15|145|8047|8192|0|
|16|1216|6976|8192|0|
|17|1575|6617|8192|0|
|18|0|8192|8192|0|
|19|2033|6159|8192|0|
|20|0|8192|8192|0|
|21|64|8128|8192|0|
|22|1695|6497|8192|0|
|23|639|7552|8191|1|
|24|262|7930|8192|0|
|25|64|8128|8192|0|
|26|3917|4275|8192|0|
|27|562|7630|8192|0|
|28|6756|1435|8191|1|
|29|7620|571|8191|1|
|30|7396|795|8191|1|
|31|7361|830|8191|1|
|Total|48875|213280|262155|5|

Commentary should review pass-002 against the earlier reading copy, preserving specialized table roles within uploads. Region 143 splits at file $23010 and the title pattern role continues in the upper portion. Review the new splits, $D935 secondary entry and five uncertainty notes. No pending formal leads.

## Round 2 — commentary in progress

Input pass-002, preserve reviewed pass-001 commentary before carry.

## Round 2 commentary complete

Pass-002 reviewed across 402 regions and 1,057 units. Seven refinements incorporated, five unknowns explained, no deferred source or new leads. RunTitle starts its selection 8 copy at file $23810 within region 397. Prior commentary preserved under analysis/round-1/commentary. Byte-identical verify and read passed, source 3cc88a12. See commentary/progress.md. Ready for redirect.

## Round 2 — redirect in progress

Input pass-002 with updated commentary, no pending leads. Review transfer scope and residual exits.

## Round 2 redirect complete, incomplete classification

Pass-002 4318cd33, source 3cc88a12, no ready leads or map changes. [Rejection review and exact ledger](redirect/r2-boundaries/review.md) checks corrected title transfer, indexed reads, split addresses and alignment against other separators and return paths. No role established for single $60 bytes at file 2F029, 383C6, 3A584, 3DF91 and 3F3F8. Counts unchanged at 262155/262160. No further concrete test pending. Source note at 3A584 reverses routine order, communicated for editorial correction. Existing [NES-1](toolkit-issues.md) limits PRG RAM edits. No new toolkit findings. Coordinator review pending.

## Final editorial acceptance — pass-002

commentary/audit.json passed for 402 regions and 1,057 units with byte-identical rebuild and refreshed reading, source 6c66add5. Corrected $3A584 order and refined labels and routine notes. Historical round 2 source in analysis/round-2/pre-audit. Five unknowns unchanged. See commentary/editorial-audit.md.

## Coordinator terminal handoff — round 2, classification incomplete

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

[Pass-002](pass-002-verification.json) remains current. The [internal map](state.json)
and [portable map](../maps/current.json) match the frozen commentary inputs.
Store and portable map validation passed. Independent verification of generated/pass-002
and the [final editorial audit](../commentary/audit.json) both rebuilt byte-identically.
The [reviewed assembly](../commentary/source/game.asm) and refreshed
[reading copy](../commentary/reading-after.asm) cover all 402 entries including
five explicit uncertainty notes. See [editorial findings](../commentary/editorial-audit.md).
All seven [leads](leads.json) were verified, none remain ready. See the
[ledger](investigation.md) for the durable per-bank counts and outcomes. Sampled
execution remains separate from the structural totals. [NES-1](toolkit-issues.md)
is a nonblocking missing battery RAM edit feature.

I compared the [first review](redirect/r1-exits/review.md) and
[second review](redirect/r2-boundaries/review.md) with both source snapshots,
the [exit and dispatch results](redirect/r1-exits/check.txt) and
[indexed read and alignment results](redirect/r2-boundaries/audit.txt).
At file $2F029 the accent branch skips the jump and spare byte. At $3DF91 the
RAM uploader already returns to the caller. At $383C6, $3A584 and $3F3F8 the
trail, ship count and loss loops return before separate entries. In all five
cases the single $60 is consistent both with a spare return and a separator.
The pattern relates the bytes to exits but cannot identify their role. The
other single zeros align successors. The accepted BIT alternative has a distinct
sprite-preservation effect and a parallel implementation. Neither constraint
extends to these five. The apparent split reference uses separate PPU loops in
a different bank, and the corrected title copy starts at $23810, outside the
gaps. No supported revised test remains. Reopen for independent entry, reader
or exit-convention evidence. No gameplay or editorial investigation is pending.

Archive selection is recorded in ../archive-options.json. The two attempt
reviews and plans and historical commentary handoffs are selected explicitly.
Only obsolete duplicates of phase instructions are omitted among additional
Markdown. No archive, publication or workspace cleanup was performed.

## Round 3 disassembly handoff — pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This counts the user's explicit exception for the final five bytes. Structural
evidence still supports 262155 bytes (48875 code and 213280 data including
text and header). The other 5 are user-authorized generic Data with unknown
meaning, Manual provenance and confidence zero. Total data including fallback
is 213285. Neither execution nor a non-code role has been established for the five.

Before writing, internal state and current map matched pass-002 exactly. The
physical complement including the header matched the authorized list exactly.
Each range is one byte. See [exit review](redirect/r1-exits/review.md) and
[boundary review](redirect/r2-boundaries/review.md). Each isolated $60 could
be a spare RTS or separator. The known paths bypass it or return first.

|File offset|Hex|Length|8 KiB PRG bank|Prior finding|
|---:|---:|---:|---:|---|
|192553|$2F029|1|23|Accent branch skips it|
|230342|$383C6|1|28|Trail loop returns|
|238980|$3A584|1|29|Ship count loop returns|
|253841|$3DF91|1|30|RAM uploader returns|
|259064|$3F3F8|1|31|Loss loop returns|

Each listed bank now has 8191 evidence-backed bytes and one fallback. Banks
0–22 and 24–27 each have 8192 evidence-backed bytes. All 32 banks have
8192 classified and 0 unknown. Header has 16 classified and 0 unknown.

Loaded pass-002 state, applied map.annotate only to IDs 398–402, validated,
saved and exported. All 397 prior entries match. The 402 regions cover the
image without overlap or gaps. State, current export and [pass-003 map](../maps/pass-003.json)
are identical. [Checkpoint verification](pass-003-verification.json) passed
portable validation and byte-identical rebuild. ROM hash unchanged.

All seven [leads](leads.json) remain verified, none ready. No new research,
gameplay or execution evidence. [NES-1](toolkit-issues.md) remains nonblocking.
Carry uncertainty into commentary for all five entries. Reopen their roles
only with independent evidence of entry, a reader or a distinguishing convention.

## Round 3 commentary handoff and redirect input

Pass-003 (1ad75cbc) unchanged. [Commentary](../commentary/progress.md)
reconciled 402 regions and 1,057 units with no outstanding ranges. Source
3b5c9839 rebuilt byte-identically and the reading copy was refreshed.
No leads consumed or produced. Proceed to redirect closure only, then strict
acceptance. Preserve the five Manual Data exceptions.

## Round 3 redirect closure

Pass-003, state and current map match (1ad75cbc). Source 3b5c9839 has a
[verified byte-identical rebuild](../commentary/progress.md). Checked each
physical interval in state. All 262,160 bytes are covered exactly once,
leaving 0 unknown ranges and 0 unknown bytes. The 397 pass-002 regions
are unchanged. IDs 398–402 exactly cover its five gaps under the user's
Manual Data exception. The [prior review](redirect/r2-boundaries/review.md)
still leaves spare RTS versus separator unresolved for each byte. No new
research or reachability claims.

[Ledger](leads.json) pass r3-closure retains verified r1-berth, r1-shop,
r1-class-pages, r1-details, r1-battle-pages, r1-colors and r1-sprite-entry.
No added, updated or ready leads. Redirect proposed and accepted zero bytes.
Closure complete. Coordinator strict audit pending.

## Round 3 terminal handoff · pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Coverage is complete under the user exception. The [final bank counts and
fallback record](manual-data-fallback.md) separate 262,155 evidence-backed
bytes from five Manual Data bytes of unresolved structural role. Independent
comparison with pass-002 confirmed that only those five entries were added.
Execution coverage remains 4,084 sampled natural sites and 7,202 combined
including RAM. No change to [scenarios](scenarios.json), no pending leads.
[NES-1](toolkit-issues.md) remains a nonblocking battery RAM editing limitation.

The configured binary validated the internal store and portable map. Both
match the frozen commentary inputs and pass-003 map (1ad75cbc). The
[generated checkpoint](pass-003-verification.json) and [reviewed assembly](../commentary/source/game.asm)
rebuilt byte-identically. Checked the five new source notes and the two
branch renames against the previous reviewed source. The [strict audit](../commentary/audit.json)
passed for 402 regions and 1,057 units, source 3b5c9839, and refreshed the
[reading copy](../commentary/reading-after.asm). No editorial work remains.

Checked the toolkit archive document contract. [Archive options](../archive-options.json)
select the fallback record, investigation plans, reviews and historical handoffs.
Only six obsolete instruction copies are omitted. All additional documents are
accounted for. The [game identification](gameplay.md) is retained. No archive,
cleanup, toolkit edit or publication was performed.
