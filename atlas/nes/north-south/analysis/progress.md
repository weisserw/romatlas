# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input is initialized workspace, no checkpoint or leads. Baseline pending.

## Round 1 disassembly handoff, pass-001b, incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Input unchanged. The only gap is file $15C0E, PRG 10 at $9BFE under [10,11,14,15]. It is the second $60 after a complete lookup that returns via $9BFD. The adjacent $9BFF helper converts coordinates into cell components and matches a homolog in pair 0. A second RTS could be a stub or residue. No entry found by call graph, little-endian target scan or sampled execution. Compare homologous train/fort layouts and any indirect or computed targets before considering a structural assignment. More ordinary play offers little discrimination. No inherited leads.

|Physical bank|Code|Data incl. image|Classified|Unknown|Observed code bytes|
|---|---:|---:|---:|---:|---:|
|Header|0|16|16|0|0|
|PRG 0|5294|2898|8192|0|1758|
|PRG 1|0|8192|8192|0|0|
|PRG 2|6886|1306|8192|0|2009|
|PRG 3|1179|7013|8192|0|11|
|PRG 4|6889|1303|8192|0|793|
|PRG 5|460|7732|8192|0|10|
|PRG 6|7553|639|8192|0|0|
|PRG 7|122|8070|8192|0|0|
|PRG 8|0|8192|8192|0|0|
|PRG 9|1799|6393|8192|0|0|
|PRG 10|6127|2064|8191|1|2025|
|PRG 11|0|8192|8192|0|0|
|PRG 12|3457|4735|8192|0|880|
|PRG 13|2621|5571|8192|0|285|
|PRG 14|1546|6646|8192|0|728|
|PRG 15|5125|3067|8192|0|3025|
|CHR 0|0|8192|8192|0|0|
|CHR 1|0|8192|8192|0|0|
|CHR 2|0|8192|8192|0|0|
|CHR 3|0|8192|8192|0|0|
|CHR 4|0|8192|8192|0|0|
|CHR 5|0|8192|8192|0|0|
|CHR 6|0|8192|8192|0|0|
|CHR 7|0|8192|8192|0|0|
|CHR 8|0|8192|8192|0|0|
|CHR 9|0|8192|8192|0|0|
|CHR 10|0|8192|8192|0|0|
|CHR 11|0|8192|8192|0|0|
|CHR 12|0|8192|8192|0|0|
|CHR 13|0|8192|8192|0|0|
|CHR 14|0|8192|8192|0|0|
|CHR 15|0|8192|8192|0|0|
|Total|49058|213101|262159|1|11524|

All 1327 regions have structural evidence, 29 labels. Commentary pending. Observed bytes span 5540 distinct physical instruction starts including artificial scenarios. [Scenario records](scenarios.json) give incremental gains. Detail capacity zero, aggregate drops zero for retained windows. See [gameplay](gameplay.md) for tested controls, normal field battle and artificially reached fort, train and victory.

[Graph](d1/graph.py) and [annotation recipe](d1/apply.py) document first-pass construction against an empty store. Do not reapply over current state. [Vector discovery](d1/vectors.discovery) found 38 candidates with no diagnostics, all corroborated. $E8A4 selects consecutive PRG slots with MMC3 registers 6 and 7. $EC51 and $EC75 resolve low-nibble directory calls in the high-nibble pair. Followed direct control flow, stopped at stacked inline streams and resolved $EC34/$FB78 dispatch arrays against index operations, adjacent records and handler bodies. Excluded spurious fallthrough after complementary or constant branches. Checked operand overlaps, accepted fetches and exact screen run expansion. [Gap review](d1/gaps2.txt) is before data annotation. Inspected code references, possible embedded JSRs, constant rows and repeated layouts. Short indirect blocks include split immediates loading $1E/$1F. Broader data runs include repeated map tiles, tile/attribute pairs, note sequences, stepped profiles and FF runs. Generic ranges do not assert internal object boundaries. CHR uses the separate iNES pattern storage extent.

Static helper contracts include the six repeated $6168,X through $617C,X tests converging on boolean returns at $9492 in pair 1, cell and screen helpers at $A02A/$A036/$A0AF, fixed C-page wrappers sharing pointer setup and callee tails, scroll delta stubs sharing X-saving prologues, paired $F2CF/$F2D9 calls and the $F114 vertical buffer writer with balanced saves, stride 32 and attribute checks. No natural reachability inferred for static paths.

[Baseline](baseline-verification.json) and [classified checkpoint](pass-001b-verification.json) both byte-identical. Earlier pass-001 captured the empty map before export finished and is superseded. Internal validation succeeded and stock validation, generation and verification used [pass-001b map](../maps/pass-001b.json). [Source](../generated/pass-001b/game.asm). [Toolkit report](toolkit-issues.md), no toolkit issues found.

## Round 1 · commentary active

Input pass-001b verified. One unknown at $15C0E. No prior commentary.

## Round 1 · commentary complete

[Commentary progress](../commentary/progress.md), [local reading copy](../commentary/reading-after.asm), [verification](c1/final-verification.json) and [redirect question](../commentary/uncertainties.md). All 1,328 scaffold entries reviewed. Fresh verification byte-identical and reading copy refreshed. No classified commentary backlog. The extra $60 at $15C0E remains unknown. In the commentary copy the next helper is FortPositionToCell, with the train equivalent at $1761. Phase-one files unchanged. Editorial acceptance pending.

## Round 1 · redirect active

Input pass-001b with verified commentary, no incoming lead IDs. Review singleton and fort identification per commentary/uncertainties.md.

## Round 1 redirect complete

[Handoff and rejection review](redirect/r1/handoff.md) for pass-001b. 49058 code, 213101 data, sole unresolved byte file $15C0E, unchanged. Four ready [refinements](leads.json) on classified material. Confirmed fort identification, layout and palette boundaries, control aliases, menu and Union ending. [Progression](scenarios.json). No toolkit issues found.

## Round 2 · disassembly active

Input pass-001b. Consume all four ready R1 refinements per [handoff](redirect/r1/handoff.md). Preserve singleton review.

## Round 2 disassembly · pass-002 · incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

[Input review](redirect/r1/handoff.md), [checks](redirect/r1/check.txt), [map edits](d2/apply.py), [comparison](d2/report.py). All four ready leads verified. No unchanged retries warranted.

R1-PAIR — Compared train6 and fort6 frames, pair selector calls and cell math. Renamed $15C0F FortPositionToCell, separated TrainPositionToCell at $1761 from the loader at $1781. Both conversions remain Static.

R1-CELLS — Confirmed selector mask, doubled directory offsets, stride, row profiles, four-tile loop and quadrant masks against the R1 report. Labeled choices, bases, masks, footing, three layouts per pair, tiles and palettes. Train slot 127 selection unclaimed. Separated numbered fort records without assuming use.

R1-CONTROL — Checked setup writes, map side indexing, g6 RAM and ending branches. $047F selected territory or negative sentinel, $0480/81 human zero or computer one, $0482 starting year index, $0483 option flags, $048A month, $048B year. Equal flags play both sequences, differing flags play panel when result equals $0480 and outcome otherwise. Both recorded victories used equal flags. Map evidence updated. Migrate RAM names in commentary.

R1-SOUND — Confirmed menu5 display, ten presses, menu4 opening fetches and selection clamps 0 through $20. Labeled 33 request bytes at $1AA1B. Playback of every entry untested.

Preserved R1-RTS review. $15C0E at $9BFE [10,11,14,15] still admits a stub or isolated residue. Return and helper boundaries unchanged. Neither saved trace adds an entry or data contract. Revisit only upon discriminating evidence. Reused [scenarios](scenarios.json) including field battle, train, fort, sound menu and both victory routes. No additional distinct supported milestone or useful new patch identified.

|Physical bank|Code|Data incl. image|Classified|Unknown|Observed code bytes|
|---|---:|---:|---:|---:|---:|
|Header|0|16|16|0|0|
|PRG 0|5294|2898|8192|0|1758|
|PRG 1|0|8192|8192|0|0|
|PRG 2|6886|1306|8192|0|2009|
|PRG 3|1179|7013|8192|0|11|
|PRG 4|6889|1303|8192|0|793|
|PRG 5|460|7732|8192|0|10|
|PRG 6|7553|639|8192|0|0|
|PRG 7|122|8070|8192|0|0|
|PRG 8|0|8192|8192|0|0|
|PRG 9|1799|6393|8192|0|0|
|PRG 10|6127|2064|8191|1|2025|
|PRG 11|0|8192|8192|0|0|
|PRG 12|3457|4735|8192|0|889|
|PRG 13|2621|5571|8192|0|1322|
|PRG 14|1546|6646|8192|0|728|
|PRG 15|5125|3067|8192|0|3027|
|CHR 0|0|8192|8192|0|0|
|CHR 1|0|8192|8192|0|0|
|CHR 2|0|8192|8192|0|0|
|CHR 3|0|8192|8192|0|0|
|CHR 4|0|8192|8192|0|0|
|CHR 5|0|8192|8192|0|0|
|CHR 6|0|8192|8192|0|0|
|CHR 7|0|8192|8192|0|0|
|CHR 8|0|8192|8192|0|0|
|CHR 9|0|8192|8192|0|0|
|CHR 10|0|8192|8192|0|0|
|CHR 11|0|8192|8192|0|0|
|CHR 12|0|8192|8192|0|0|
|CHR 13|0|8192|8192|0|0|
|CHR 14|0|8192|8192|0|0|
|CHR 15|0|8192|8192|0|0|
|Total|49058|213101|262159|1|12572|

All 1398 regions have evidence, 54 labeled. Identical physical code/data complement to pass-001b. [Menu](redirect/r1/menu4.json) and [edited Union ending](redirect/r1/union7.json) add 459 starts and 1048 observed bytes to the internal map, now 5999 starts. Counts include artificial visits. No new execution this pass.

Internal validation and export succeeded. [Map](../maps/pass-002.json), [generated source](../generated/pass-002/game.asm), [byte-identical checkpoint](pass-002-verification.json). Commentary still reflects pass-001b. Migrate by offset across changed IDs, splits and provenance, update aliases and review current source. [Toolkit report](toolkit-issues.md), no toolkit issues found.

## Round 2 · commentary active

Migrate pass-001b commentary to pass-002 after preserving round 1. Apply R1-PAIR, R1-CELLS, R1-CONTROL, R1-SOUND. Check immediate constants in bank switching and elsewhere.

## Round 2 · redirect active

Input pass-002, verified current commentary. Review R1-RTS against changed evidence and outstanding questions.

## Round 2 redirect handoff

Pass-002 verified commentary. [Review and recipes](redirect/r2/handoff.md) matched separated address bytes to animation, route, sprite, rectangle, endpoint and palette consumers. R2-SCENE and R2-FIELDS ready together. R1-RTS remains blocked, sole unknown physical $15C0E. No classification or execution change.

Round 2 commentary output at pass-002 reviewed 1399 entries and 1993 units, verified byte-identical per [handoff](../commentary/progress.md) and [verification](c2/final-verification.json).

## Round 3 · disassembly active

Input pass-002 and R2-SCENE, R2-FIELDS from [round 2](redirect/r2/handoff.md).

## Round 3 disassembly · pass-003 · incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Rechecked the [split-address proposals and consumers](redirect/r2/handoff.md), reran [record checks](redirect/r2/scene.py) and [boundary checks](redirect/r2/check.py) on round 2 source. [Map edits](d3/apply.py) list all 27 Static data intervals totaling 1757 previously classified bytes with effective contexts. [Comparison](d3/report.py) confirms unchanged code, data and observed coverage.

R2-SCENE verified. Confirmed actor and action indexing, seven counted sequences and 39 dimension-sized sprite groups. Retained the physical split at $1A010 within the $9FF0 record. Included four outcome actor columns and ten goal Y entries, five pattern selectors, a palette and three FF-terminated grid routes. Natural selection of every entry remains untested.

R2-FIELDS verified. Confirmed ten four-byte legs through LoadEndpoints, five literal tile rectangles and one solid panel through separate row loops, four opening color triples and two additional 32-byte fade palettes.

R1-RTS remains blocked at file $15C0E, CPU $9BFE [10,11,14,15]. [Review](redirect/r1/handoff.md) and [word tests](redirect/r1/check.txt) still apply. The first return closes the palette reader and the helper starts one byte later than the disputed byte. Neither the flank comparison nor direct reference tests separate a standalone return from residue. New data consumers do not target this byte. Reopen for independent entry or data evidence only. Reused [gameplay](scenarios.json) through campaign, all three encounter systems, both victories, cannon sequence and sound menu. Earlier failed inputs superseded. No additional distinct supported milestone or informative patch identified.

|Physical bank|Code|Data incl. image|Classified|Unknown|Observed code bytes|
|---|---:|---:|---:|---:|---:|
|Header|0|16|16|0|0|
|PRG 0|5294|2898|8192|0|1758|
|PRG 1|0|8192|8192|0|0|
|PRG 2|6886|1306|8192|0|2009|
|PRG 3|1179|7013|8192|0|11|
|PRG 4|6889|1303|8192|0|793|
|PRG 5|460|7732|8192|0|10|
|PRG 6|7553|639|8192|0|0|
|PRG 7|122|8070|8192|0|0|
|PRG 8|0|8192|8192|0|0|
|PRG 9|1799|6393|8192|0|0|
|PRG 10|6127|2064|8191|1|2025|
|PRG 11|0|8192|8192|0|0|
|PRG 12|3457|4735|8192|0|889|
|PRG 13|2621|5571|8192|0|1322|
|PRG 14|1546|6646|8192|0|728|
|PRG 15|5125|3067|8192|0|3027|
|CHR 0|0|8192|8192|0|0|
|CHR 1|0|8192|8192|0|0|
|CHR 2|0|8192|8192|0|0|
|CHR 3|0|8192|8192|0|0|
|CHR 4|0|8192|8192|0|0|
|CHR 5|0|8192|8192|0|0|
|CHR 6|0|8192|8192|0|0|
|CHR 7|0|8192|8192|0|0|
|CHR 8|0|8192|8192|0|0|
|CHR 9|0|8192|8192|0|0|
|CHR 10|0|8192|8192|0|0|
|CHR 11|0|8192|8192|0|0|
|CHR 12|0|8192|8192|0|0|
|CHR 13|0|8192|8192|0|0|
|CHR 14|0|8192|8192|0|0|
|CHR 15|0|8192|8192|0|0|
|Total|49058|213101|262159|1|12572|

All 1408 regions have evidence, 81 labeled. 5999 observed instruction starts from prior natural and edited routes. No new execution. Internal validation and export succeeded. [Map](../maps/pass-003.json), [source](../generated/pass-003/game.asm), [byte-identical checkpoint](pass-003-verification.json). Preserve round 2 commentary and migrate by physical offset through data splits and new labels. Update split immediates and review current source. [Toolkit report](toolkit-issues.md), no toolkit issues found.

## Round 3 · commentary active

Input pass-003, preserve round 2 commentary and integrate R2-SCENE and R2-FIELDS.

## Round 3 · commentary verified

[Handoff](../commentary/progress.md) · [inventory](c3/inventory.txt) · [byte-identical verification](c3/final-verification.json). Pass-003 reading copy refreshed. All 1,409 entries and 2,016 units reviewed. No deferred classified ranges. Physical $15C0E remains unknown. Editorial acceptance pending.

## Round 3 · redirect active

Input pass-003 after verified [commentary](../commentary/progress.md), 1409 reviewed entries and 2016 units. R2-SCENE and R2-FIELDS integrated. Review residual R1-RTS against changes.

## R3 redirect • pass-003 verified current commentary

Reviewing changed data boundaries, field references and bank context against R1-RTS, prior generic inspections and progression. No retry unless a changed premise discriminates a competing role. 22 GiB free, no scratch in analysis.

R3 intermediate • [Checks](redirect/r3/check.py) aligned the uncertain indirect blocks with read sizes, selectors and terminators. Initial preview of map triples used the wrong pair translation. Correct +16 for pair 2 yields eight exact terminal triples. Meter pointers leave three packed groups on each side. Fixed sprite directory ends with ten identical words at the following code address. Preserve both limits.

R3 completed • [handoff](redirect/r3/handoff.md), R3-FIELD, R3-MAP and R3-DISPLAY ready. Exact complement unchanged at physical $15C0E. R1 rejection retained. 22 GiB free, no scratch.

## Round 4 · disassembly active

Input pass-003 and all three ready refinements in [R3](redirect/r3/handoff.md).

## Round 4 disassembly · pass-004 · incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Rechecked [selectors and consumers](redirect/r3/handoff.md) against the round 3 reading copy. [Record checks](redirect/r3/check.py) reproduced [the exact report](redirect/r3/check.txt) before editing. [Map edits](d4/apply.py) replace 29 Static data intervals with 101 totaling 15214 previously classified bytes, with effective contexts. [Comparison](d4/report.py) confirms unchanged code, data and observed coverage.

R3-FIELD verified. Confirmed five distinct terrain and attribute origins, two-part field graphics, twelve object sets and driver comparisons. Y remains twice Layout in the 960-byte copy, so both addresses shift and up to eight attribute bytes are included. Attribute staging resets Y.

R3-MAP verified. Confirmed eight income routes with test IDs equal to the ownership sets after their first two IDs. Driver sets identical, followed by 26 rows of weights. Separated graphic, mask and color tables. Second token path spans the $A000 split in [4,5,14,15] with Y of pair 38 and five further bytes in PRG 5.

R3-DISPLAY verified. Confirmed year streams, panel glyphs and rectangles, fighter adjustments, meter and note display tables and fixed sprite groups. Only middle ten meter groups directly addressed. Ten end words at the end of the fixed directory match the following code address. No selection inferred for either exception.

R1-RTS remains blocked at file $15C0E, CPU $9BFE [10,11,14,15]. [Review](redirect/r1/handoff.md) and [word tests](redirect/r1/check.txt) still apply. The first return closes the palette reader and the helper starts one byte later than the disputed byte. Neither the flank comparison nor direct reference tests separate a standalone return from residue. New data consumers do not target this byte. Reopen for independent entry or data evidence only. Reused [gameplay](scenarios.json) through campaign, all three encounter systems, both victories, cannon sequence and sound menu. Earlier failed inputs superseded. No additional distinct supported milestone or informative patch identified.

|Physical bank|Code|Data incl. image|Classified|Unknown|Observed code bytes|
|---|---:|---:|---:|---:|---:|
|Header|0|16|16|0|0|
|PRG 0|5294|2898|8192|0|1758|
|PRG 1|0|8192|8192|0|0|
|PRG 2|6886|1306|8192|0|2009|
|PRG 3|1179|7013|8192|0|11|
|PRG 4|6889|1303|8192|0|793|
|PRG 5|460|7732|8192|0|10|
|PRG 6|7553|639|8192|0|0|
|PRG 7|122|8070|8192|0|0|
|PRG 8|0|8192|8192|0|0|
|PRG 9|1799|6393|8192|0|0|
|PRG 10|6127|2064|8191|1|2025|
|PRG 11|0|8192|8192|0|0|
|PRG 12|3457|4735|8192|0|889|
|PRG 13|2621|5571|8192|0|1322|
|PRG 14|1546|6646|8192|0|728|
|PRG 15|5125|3067|8192|0|3027|
|CHR 0|0|8192|8192|0|0|
|CHR 1|0|8192|8192|0|0|
|CHR 2|0|8192|8192|0|0|
|CHR 3|0|8192|8192|0|0|
|CHR 4|0|8192|8192|0|0|
|CHR 5|0|8192|8192|0|0|
|CHR 6|0|8192|8192|0|0|
|CHR 7|0|8192|8192|0|0|
|CHR 8|0|8192|8192|0|0|
|CHR 9|0|8192|8192|0|0|
|CHR 10|0|8192|8192|0|0|
|CHR 11|0|8192|8192|0|0|
|CHR 12|0|8192|8192|0|0|
|CHR 13|0|8192|8192|0|0|
|CHR 14|0|8192|8192|0|0|
|CHR 15|0|8192|8192|0|0|
|Total|49058|213101|262159|1|12572|

All 1480 regions have evidence, 182 labeled. 5999 observed instruction starts from prior natural and edited routes. No new execution. Internal validation and export succeeded. [Map](../maps/pass-004.json), [source](../generated/pass-004/game.asm), [byte-identical checkpoint](pass-004-verification.json). Preserve round 3 commentary and migrate by physical offset through data splits and new labels. Update split immediates, army option naming and meter comments (round 3 line 29228). Review current source. [Toolkit report](toolkit-issues.md), no toolkit issues found.

## Round 4 · commentary active

Input pass-004, preserve round 3 and integrate R3-FIELD, R3-MAP and R3-DISPLAY.

## Round 4 · commentary complete

[Handoff](../commentary/progress.md) on verified pass-004. R3-FIELD, R3-MAP and R3-DISPLAY integrated. All 1,481 scaffold entries and 2,089 units reviewed, no current readability backlog. [Fresh rebuild](c4/final-verification.json) byte-identical and reading copy refreshed. Physical $15C0E remains unknown. No new structural question. Return to redirect with editorial acceptance pending.

## Round 4 · redirect active

Input pass-004 with verified [commentary](../commentary/progress.md), 1481 reviewed entries and 2089 units. R3-FIELD/MAP/DISPLAY integrated.

## Round 5 · disassembly active

Input pass-004. Review four ready R4 leads and credits evidence in [handoff](redirect/r4/handoff.md).

## Round 5 disassembly · pass-005 · incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Reproduced [record checks](redirect/r4/check.txt) before edits and inspected [consumers and boundaries](redirect/r4/handoff.md). [Changes](d5/apply.py) cover 5530 previously classified data bytes in 58 Static intervals. [Comparison](d5/report.py) confirms unchanged structural complement. [Credits aggregate](redirect/r4/credits.json) adds 28 starts and 67 bytes in PRG 9 [8,9,14,15] from 523 roots. [Trace log](redirect/r4/play.log) has zero aggregate loss, detailed events discarded. Reused [progression](scenarios.json) through campaign, field, train, fort, sound, both outcomes, cannon and staff. No new execution or distinct promising shortcut.

R4-STAFF verified. Year clear and set masks, three panel rectangles, palette and twelve staff streams verified through exact stops. Equal control flags replace the mask with $55. Edited zero mask visit only.

R4-MENU verified. Nine words share six rank rectangles. Sum 0 through 45 selects 46 rectangles. Peak selects marker X, zero bypasses it. Selection of every level untested.

R4-PATCH verified. Fourteen rectangles, probe coordinates, gauge directories and eight templates per side verified. FieldPaintFieldColors copies literal tiles to terrain RAM at stride 32. Physical 24283 selection unresolved. Six following 82-byte repeats share suffix only with preceding tail, reader unknown.

R4-TRAIN verified. Six pairs at 6286 match suffixes of final six 52-byte records and shared field. Both 499-byte structures agree on 17 record, suffix and shared field targets. Retained split at 8208 within sixth record. No reader or earlier directory extent inferred.

R1-RTS remains blocked at physical $15C0E, CPU $9BFE [10,11,14,15]. [Direct tests](redirect/r1/check.txt), [alignment](redirect/r2/check.txt) and [review](redirect/r4/handoff.md) unchanged. Prior return closes palette reader, helper starts at $9BFF. Train flanks match without extra byte. This excludes a required second return, and tested references supply no separate entry. Isolated return and residue remain possible. New consumers do not distinguish them. Reopen only for discriminating entry or data evidence.

|Physical bank|Code|Data incl. image|Classified|Unknown|Observed code bytes|
|---|---:|---:|---:|---:|---:|
|Header|0|16|16|0|0|
|PRG 0|5294|2898|8192|0|1758|
|PRG 1|0|8192|8192|0|0|
|PRG 2|6886|1306|8192|0|2009|
|PRG 3|1179|7013|8192|0|11|
|PRG 4|6889|1303|8192|0|793|
|PRG 5|460|7732|8192|0|10|
|PRG 6|7553|639|8192|0|0|
|PRG 7|122|8070|8192|0|0|
|PRG 8|0|8192|8192|0|0|
|PRG 9|1799|6393|8192|0|67|
|PRG 10|6127|2064|8191|1|2025|
|PRG 11|0|8192|8192|0|0|
|PRG 12|3457|4735|8192|0|889|
|PRG 13|2621|5571|8192|0|1322|
|PRG 14|1546|6646|8192|0|728|
|PRG 15|5125|3067|8192|0|3027|
|CHR 0|0|8192|8192|0|0|
|CHR 1|0|8192|8192|0|0|
|CHR 2|0|8192|8192|0|0|
|CHR 3|0|8192|8192|0|0|
|CHR 4|0|8192|8192|0|0|
|CHR 5|0|8192|8192|0|0|
|CHR 6|0|8192|8192|0|0|
|CHR 7|0|8192|8192|0|0|
|CHR 8|0|8192|8192|0|0|
|CHR 9|0|8192|8192|0|0|
|CHR 10|0|8192|8192|0|0|
|CHR 11|0|8192|8192|0|0|
|CHR 12|0|8192|8192|0|0|
|CHR 13|0|8192|8192|0|0|
|CHR 14|0|8192|8192|0|0|
|CHR 15|0|8192|8192|0|0|
|Total|49058|213101|262159|1|12639|

All 1495 regions have evidence, 236 labeled. Observed starts 6027 including artificial routes. Internal validation and export succeeded. [Map](../maps/pass-005.json), [source](../generated/pass-005/game.asm), [byte-identical checkpoint](pass-005-verification.json). Migrate round 4 commentary by offset including merged repeats and split code. Correct terrain writes, outcome mask, credits and meter descriptions. 22 GiB free, no analysis scratch. [Toolkit report](toolkit-issues.md), no toolkit issues found.

Round 4 redirect [handoff](redirect/r4/handoff.md) produced R4-STAFF, R4-MENU, R4-PATCH, R4-TRAIN and retained R1-RTS disposition at pass-004.

## Round 5 · commentary active

Input pass-005, preserve round 4 and integrate four verified R4 leads.

Round 5 [commentary handoff](../commentary/progress.md) integrated R4-STAFF, MENU, PATCH and TRAIN across pass-005. All current source covered, 1,496 entries and 2,135 units reviewed. [Final verification](c5/final-verification.json) byte-identical, reading copy refreshed. Physical $15C0E remains unknown. Editorial acceptance pending.

## Round 5 · redirect active

Input pass-005 with verified [commentary](../commentary/progress.md), 1496 reviewed entries and 2135 units. R4-STAFF/MENU/PATCH/TRAIN integrated.

Round 5 [redirect handoff](redirect/r5/handoff.md) incomplete. No ready leads. Physical $15C0E unresolved, R1-RTS review retained. Final credits command matches visited sound menu.

## Round 5 · coordinator rejection review and final editorial acceptance

Reviewed [R5](redirect/r5/handoff.md), [R1 method](redirect/r1/check.py), [measurements](redirect/r1/check.txt), [stream starts](redirect/r2/check.txt), the current source near FortReadCellPalette, the actual ROM and [fort roots](d1/fort6.json). Confirmed the 77/22-byte matches around the train omission and the artificial fetch at 89101 in slots 10/11/14/15. The palette call and the caller each already have their own return. The analogous second return at physical $CC5E has its own jumps. Here the supported directory, attribute and dispatch paths do not cover the singleton. The encoding tests rule out only the tested forms. There is no adjacent uniform run or independent format that would justify generic data. A separate empty routine and isolated residue both remain plausible. No narrower claim or new test follows from the later data revisions. R1-RTS remains unresolved, no ready IDs. The [milestones](scenarios.json) include edited credits and the card's command leads to the already visited sound screen. Accept terminal incomplete for structural analysis, pending editorial acceptance on pass-005.

## Terminal handoff · pass-005 · classification incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

The rounded percentage includes 49,058 code bytes and 213,101 data bytes including the header and CHR. One unknown remains at physical $15C0E, CPU $9BFE under [10,11,14,15]. See the rejection review above. A distinct entry or independent data contract could reopen it. The [lead record](leads.json) retains 13 verified refinements and the unresolved R1-RTS, with no ready lead or unfinished investigation. Observed code covers 12,639 bytes across 6,027 starts including artificial routes. Natural credits access remains unverified.

The internal store and [current map](../maps/current.json) validated against the unchanged input and match [pass-005](pass-005-verification.json) and both frozen commentary files. The [final editorial review](../commentary/editorial-audit.md) supersedes pending acceptance notes. The [audit](../commentary/audit.json) reviewed all 1,496 entries and 2,135 units and rebuilt the complete input byte for byte. [Reading copy](../commentary/reading-after.asm) and [uncertainties](../commentary/uncertainties.md) are current. No toolkit issues found [through this handoff](toolkit-issues.md). The premature pass-001 is historical only.

[Archive options](../archive-options.json) retain the additional research, prior commentary handoffs and limitations. Only superseded instruction copies are marked for omission. No archive, publication or cleanup performed.

## Round 6 disassembly · pass-006 · batch exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Before editing, the union of Code, Data and Image over physical [0,262160) left exactly [[89102,1]] (decimal offset,length) in both analysis/state.json and maps/current.json. Both matched pass-005. The user authorized a batch exception to structural proof only for [89102,89103), physical [$15C0E,$15C0F), PRG 10, CPU $9BFE under [10,11,14,15]. Reused the round 5 rejection review without new gameplay or research. An empty routine and isolated residue remain plausible. No use or reachability established. [R1-RTS](leads.json) remains blocked as a research question, with 13 other leads verified and none ready.

map.annotate added unlabeled generic Data ID 1625, Manual, confidence 0.0, meaning unknown. The total includes one manual exception and 262159 evidence-backed bytes. PRG 10 now has 6127 code and 2065 data bytes, 8192 classified and zero unknown. All other bank counts match the pass-005 table above. Totals are 49058 code and 213102 data including images and header. Observations unchanged at 12639 bytes including artificial routes.

map.validate passed before and after annotation. Saved state, current export and [pass-006](../maps/pass-006.json) match. Only the annotation and next ID changed. Sorted regions cover the entire file without overlap. [Checkpoint](pass-006-verification.json) validated and rebuilt the unchanged input byte for byte. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Commentary should reconcile the former gap in [pass-006 source](../generated/pass-006/game.asm) and retain the ambiguity.

## Round 6 commentary · pass-006

[Previous commentary](round-5/commentary/) preserved in full. [Current review](../commentary/progress.md) covers all 1,496 regions and 2,135 units with no deferred ranges. The singleton at physical $15C0E now carries a manual Data exception note. R1-RTS remains unresolved. [Editorial review](../commentary/editorial-audit.md) and [strict audit](../commentary/audit.json) passed, with a byte-identical rebuild and refreshed [reading copy](../commentary/reading-after.asm#L26739).

## Round 6 redirect · terminal handoff · pass-006

[Checkpoint](pass-006-verification.json) and [strict commentary audit](../commentary/audit.json) both report byte-identical rebuilds. The current map matches pass-006 and the reviewed source matches the audit. All 262,160 bytes are mapped, including the sole user-authorized Manual Data exception [[89102,1]]. Zero unmapped bytes. The [prior review](redirect/r5/handoff.md) stands. R1-RTS remains ambiguous and blocked, 13 leads verified, none ready. No new or updated leads, proposed bytes or pending redirect work. No research resumed.

## Coordinator acceptance · pass-006

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

All 262,159 previously supported bytes retain their original annotations. The remaining byte at physical [89102,89103) counts only by the user's Manual Data exception. The [retained conclusion](investigation.md) preserves R1-RTS uncertainty. No new leads consumed or produced.

Independently validated the store and portable map and verified the checkpoint and commented source against the unchanged input. The [strict audit](../commentary/audit.json) passed for 1,496 regions and 2,135 units. All physical ranges agree with the map and the reading copy matches the source. No toolkit issues found in this pass. See [report](toolkit-issues.md).

Checked scripts/archive.py selection rules against every Markdown path. [Archive options](../archive-options.json) retain 19 additional documents, including the previous editorial review. The 15 omissions are duplicate instructions. Verified the preserved game profile against [release sources](gameplay.md). Ready for archive under the exception. No archive, publication or cleanup performed.
