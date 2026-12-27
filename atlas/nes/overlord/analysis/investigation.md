# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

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

### Structural review and reproduction

Bank numbers in the scripts and map evidence describe 16 KiB MMC1 selections.
The actual views use physical 8 KiB pairs 2n/2n+1 with 30/31 fixed. Fixed code
leaves variable slots unspecified. See r1cov for sampled aliases and full contexts.
Configured serve loaded the initial empty state. rd.py static discover_context
from vector words $FFB0/$C5F3/$FFDB, 4000 budget, no observed edges,
gave 273 candidates without diagnostics. The reset $9FFF write stops propagation.
The replicated tails differ in local JSR and NMI target. Serial control writes,
RTI, delay and jump into $C006 match across copies. The map models low aliases
for nonfinal banks. It does not claim alternate reset execution.

rflow uses 256 toolkit decodes for instruction widths and a direct branch/call
walk, stopping on indirect transfers, interrupt returns and returns. $D8B6 caches
selection in $69, $D8B8 serializes A at $E000. The fixed $C88E veneers visibly
select, call, restore and return. $C4BC selects 9 then 8 for $A770/$BC00
jump strips. $C7A8 and $C7B8 select 14/13 and preserve the service number.
Selector wrappers, the two $8000 jump consumers, $801C phase dispatch and
$9E2E icon dispatcher bound the corresponding vectors. All handlers lead to
coherent state accesses, calls and exits. BIT $2C used to skip two-byte
alternatives is represented by the full BIT instruction. Evidence lists the
secondary starts, which also join on the same next instruction.

Additional structurally inferred routines include bank 13 $8E19 shift/add loop,
14 $8603 home-outcome mirror, $870C palette animation, $9517/$A123 matching
terminal-message stores and cooldowns, $B591 repeated PPU writes, $B7C8
duplicate of $D151 sprite adjustment, $B82E/$B8B6 and $B999 OAM setup/clear,
$BF0F/$BF45 shared planet index and stat loads, fixed $C512 state reset,
$D10D sprite grid, $E1AC toggling counter, $E5E7 repeated PPU stores joining
$E607, $FCD5 vblank call leading into the following routine. RAM templates
are data in backing ROM, established by copy loops at $D762, $E2B2, $E415 and
$EB10. Their RAM execution is distinct. All primary intervals redecoded before
annotation. No unmatched instruction overlap or illegal opcode in the walk.

Reviewed residual patterns, edges and same-bank operand references with
rgaps.py, raudit.py, short interval hex inspection and a per-bank opcode scan.
Large low-bank gaps have repeating bit planes, tile runs, tile indices and
small lookup bands. Apparent long legal runs include a regular pointer stride
at 0:$AA8B, attribute patterns at 5:$B992, split address strips at 11:$8382
and $9DAE, and printable messages at 13:$B4AA. No supported alternate flow
there. $8815 in 14 starts the descending $60/$40/$20/$00 table read by
the preceding routine. $C2F8 is eight identical NOP encodings between RTS
and aligned $C300, treated as generic non-code. Data grouping does not assert
that all bytes belong to one format. Revisit any conflicting incoming edges.
Views and provenance apply to the primary decode. Aggregate samples are
supporting evidence only. Implementation probes are initial-pass scripts,
not incremental editors. Do not apply rmap.py to the populated store.

## Round 1 redirect

[Attempt and residual review](redirect/r1-exits/review.md) and [audit](redirect/r1-exits/check.txt) cover all five bytes, 16 generic intervals, transfer overlaps and secondary BIT paths. [Combined batch](leads.json) ready for independent structural review. Primary map unchanged.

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
