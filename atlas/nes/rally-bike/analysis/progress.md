# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Initialized workspace, no input checkpoint or leads. Baseline pending.

## Round 1 disassembly · pass-001 · incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

|PRG 8 KiB|Code|Data incl. image and padding|Classified|Unknown|
|---|---:|---:|---:|---:|
|header|0|16|16|0|
|0|0|8192|8192|0|
|1|619|7573|8192|0|
|2|0|8192|8192|0|
|3|731|7461|8192|0|
|4|0|8192|8192|0|
|5|1349|6843|8192|0|
|6|0|8192|8192|0|
|7|3017|5175|8192|0|
|8|0|8192|8192|0|
|9|728|7464|8192|0|
|10|0|8192|8192|0|
|11|263|7929|8192|0|
|12|0|8192|8192|0|
|13|642|7550|8192|0|
|14|8148|42|8190|2|
|15|5961|2231|8192|0|

21458 code and 109628 data bytes in 559 regions with evidence throughout. 5797 unique ROM instruction starts observed covering 12756 bytes (8614 bytes in unedited runs). Frame sampling, no aggregate losses. Detail capacity zero by design.

Baseline and [pass-001](pass-001-verification.json) validated and rebuilt byte-identically. Internal map validated before save/export. [Map](../maps/pass-001.json), [source](../generated/pass-001/game.asm), [routes](scenarios.json), [analysis](d1/notes.md). Empty lead queue, no IDs to disposition. Only unresolved bytes are file $1DAFC–$1DAFD, CPU $DAEC–$DAED, PRG 14. Review potential timing entry versus alignment in redirect. No toolkit issues found in [report](toolkit-issues.md). Commentary and editorial review pending.

## Round 1 · commentary active

Input pass-001, printed rounded coverage with two unknown bytes. No lead IDs.

## Round 1 · commentary · pass-001

All currently classified source reviewed, including header and all sixteen PRG banks. [Handoff](../commentary/progress.md), [review](../commentary/review.json), [reading copy](../commentary/reading-after.asm), [verification](../commentary/verification.json). Rebuilt byte-identically. Map, observations and scenarios unchanged. No toolkit issues found in [report](toolkit-issues.md). Final editorial audit pending.

Classification remains incomplete. File $1DAFC–$1DAFD in PRG 14 retains an explicit unknown note. [Redirect question](../commentary/uncertainties.md) covers the two EA bytes between SplitStatus and EnableDisplay. No formal lead IDs.

## Round 1 · redirect active

Input pass-001 and verified commentary. Investigate the residual pair and review other actionable evidence.

## Round 1 redirect · pass-001 · incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

[Handoff](redirect/r1-display/handoff.md) and [exact complement/rejection review](redirect/r1-display/ledger.md). Per-bank classification and verification unchanged. R1-display blocked on $1DAFC–$1DAFD despite stack-path, timing and placement checks. [R1-streams and R1-parts](leads.json) ready for independent review of 5,750 already classified bytes across course, parts and ending blocks. No map edits or new unknown coverage. [Artificial progression](scenarios.json) includes active samples on pages 1/2/4 and music-completion shortcuts from ending tally through GAME OVER to title. 5,906 observed starts covering 13,003 instruction bytes in total, 8,614 bytes unedited. No toolkit issues found in [report](toolkit-issues.md). Next phase disassembly.

## Round 2 · disassembly active

Input pass-001, R1-streams and R1-parts from [redirect](redirect/r1-display/handoff.md).

## Round 2 disassembly · pass-002 · incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

|PRG 8 KiB|Code|Data incl. image and padding|Classified|Unknown|
|---|---:|---:|---:|---:|
|header|0|16|16|0|
|0|0|8192|8192|0|
|1|619|7573|8192|0|
|2|0|8192|8192|0|
|3|731|7461|8192|0|
|4|0|8192|8192|0|
|5|1349|6843|8192|0|
|6|0|8192|8192|0|
|7|3017|5175|8192|0|
|8|0|8192|8192|0|
|9|728|7464|8192|0|
|10|0|8192|8192|0|
|11|263|7929|8192|0|
|12|0|8192|8192|0|
|13|642|7550|8192|0|
|14|8148|42|8190|2|
|15|5961|2231|8192|0|

All 613 regions have evidence. 21,458 code bytes and 109,628 data bytes. 5,906 observed instruction starts cover 13,003 bytes, including 8,614 in unedited scenarios.

[Handoff](d2/handoff.md) and [bounds](d2/bounds.txt). Verified R1-streams (12 music channels and all six connected course streams) and R1-parts (image transfers, pointers and layout). [Scenarios](scenarios.json) reused through ending and title return. Added artificial provenance for 247 bytes from eight redirect captures. R1-display still blocked at PRG 14 $DAEC–$DAED, file $1DAFC–$1DAFD. No new timing or alignment evidence.

Internal map validated and saved, export identical to [pass-002](../maps/pass-002.json). [Source](../generated/pass-002/game.asm) [rebuilt byte-identically](pass-002-verification.json). Prior commentary preserved for full current-source review. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 · commentary active

Input pass-002, rounded percentage and exact residual printed. Carry review from pass-001.

## Round 2 · commentary · pass-002

All current source reviewed, 614 entries and 808 unit slices. [Handoff](../commentary/progress.md), [inventory](../commentary/review.json), [byte-identical verification](../commentary/verification.json), [reading copy](../commentary/reading-after.asm). Preserved [round 1](round-1/commentary/). R1-streams and R1-parts integrated. No deferred classified ranges. R1-display remains blocked at file $1DAFC–$1DAFD, PRG 14. Classification, scenarios and observed coverage unchanged. Editorial audit pending. Next phase redirect. No toolkit issues found in [report](toolkit-issues.md).

## Round 2 · redirect active

Input pass-002 and verified commentary. R1-streams and R1-parts verified. Reassess residual and changed evidence.

## Round 2 · redirect · pass-002 · incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

[Handoff](redirect/r2-screen/handoff.md) · [exact complement and results](redirect/r2-screen/results.txt) · [leads](leads.json). R1-streams and R1-parts verified previously. R1-display remains blocked, file $1DAFC–$1DAFD in PRG 14. R2-screen and R2-audio ready for joint disassembly review of 17,861 previously classified bytes. Layout indices distinguish stored images despite overlapping uploads. Instrument widths, octave comparisons and command durations separate sound structures. No map, ROM, observation or source changes. Reused [scenarios](scenarios.json) through title return. [Pass verification](pass-002-verification.json) and [commentary verification](../commentary/verification.json) remain applicable. No toolkit issues found in [report](toolkit-issues.md). Next phase disassembly.

## Round 3 · disassembly active

Input pass-002, R2-screen and R2-audio from [redirect](redirect/r2-screen/handoff.md).

## Round 3 disassembly · pass-003 · incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

|PRG 8 KiB|Code|Data incl. image and padding|Classified|Unknown|
|---|---:|---:|---:|---:|
|header|0|16|16|0|
|0|0|8192|8192|0|
|1|619|7573|8192|0|
|2|0|8192|8192|0|
|3|731|7461|8192|0|
|4|0|8192|8192|0|
|5|1349|6843|8192|0|
|6|0|8192|8192|0|
|7|3017|5175|8192|0|
|8|0|8192|8192|0|
|9|728|7464|8192|0|
|10|0|8192|8192|0|
|11|263|7929|8192|0|
|12|0|8192|8192|0|
|13|642|7550|8192|0|
|14|8148|42|8190|2|
|15|5961|2231|8192|0|

All 697 regions have evidence. 21,458 code and 109,628 data bytes. Execution unchanged at 5,906 observed starts covering 13,003 bytes including 8,614 in unedited runs. Reused [progression](scenarios.json) through artificial ending and title return.

[Handoff](d3/handoff.md) and [bounds](d3/bounds.txt). Verified R2-screen and R2-audio plus connected directories, refining 18,125 already classified bytes. R1-display remains blocked at PRG 14 CPU $DAEC–$DAED, file $1DAFC–$1DAFD. Neither delay nor spacing distinguished by these new data references.

Validated and saved internal state equals [pass-003](../maps/pass-003.json) and current export. [Source](../generated/pass-003/game.asm) [rebuilt byte-identically](pass-003-verification.json). Full current commentary next. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 · commentary active

Input pass-003, rounded coverage and exact residual printed. Carry review from pass-002.

## Round 3 · commentary · pass-003

All current source reviewed. [Handoff](../commentary/progress.md), [inventory](../commentary/review.json), [verification](../commentary/verification.json), [reading copy](../commentary/reading-after.asm). Preserved [round 2](round-2/commentary/). Integrated R2-screen and R2-audio over 18,125 bytes, verified byte-identically. No classified ranges deferred. Classification and scenarios unchanged. R1-display remains blocked at file $1DAFC–$1DAFD, PRG 14. Editorial audit pending. Next phase redirect. No toolkit issues found in [report](toolkit-issues.md).

## Round 3 · redirect active

Input pass-003, verified commentary after R2-screen and R2-audio. Assess remaining avenues and existing rejection.

## Round 3 · redirect · pass-003 unchanged · incomplete

[Review and exact complement](redirect/r3-review/handoff.md) · [checks](redirect/r3-review/results.txt) · [leads](leads.json). State equals checkpoint. ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown). R2-screen and R2-audio verified previously. Compared HUD tile runs to status writers and changed screen loaders. Recorded editorial details without new structural boundaries. R1-display reviewed and still blocked at $1DAFC–$1DAFD in PRG 14. No ready leads, no accepted or proposed bytes. Coordinator to assess terminal rejection. No toolkit issue found.

## Round 3 · coordinator rejection review · final editorial acceptance pending

I checked the [review](redirect/r3-review/handoff.md), [earlier ledger](redirect/r1-display/ledger.md), [control and stack audit](redirect/r1-display/audit.txt), input bytes and current SplitStatus, EnableDisplay, ApplyScroll, UploadRoadPalette and PrimePpuControl. All three checkpoints have identical physical code coverage. The fixed-bank bytes at file $1DAFB are RTS, EA, EA, JSR $DAFC. No encoded $DAEB–$DAED words and all 29 $DAEE words in JSRs. The stack audit bears on supported paths only. Even allowing uncalled static entries, the two-cycle and four-cycle variants have no independent phase requirement or device setup. The synchronized countdown and directly targeted palette delay show why a short EA run here is insufficient generic data evidence. Neither even alignment nor the opposed branch crossing changes explain the pair or a one-byte prefix. Forced entry would demonstrate both delays equally. No new inference from the HUD, sound or progression results changes this comparison. I accept the localized R1-display rejection and terminal incomplete classification at pass-003. No ready leads. Incorporate HUD findings in final editorial acceptance and audit.

## Terminal handoff · pass-003 · classification incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

Rally Bike, US NES. The percentage rounds up. File $1DAFC–$1DAFD in PRG 14 is unresolved as discussed above. 21,458 code, 65,122 Data, 42,608 Image and 1,898 Padding bytes, header included. [Scenarios](scenarios.json) record 13,003 observed code bytes including 8,614 from unedited routes, with artificial course and ending transitions. No separate credits confirmed.

The configured binary validated [internal state](state.json) and [portable map](../maps/current.json). Both match [pass-003](../maps/pass-003.json) and frozen commentary inputs. [Checkpoint](pass-003-verification.json) and [current commentary](../commentary/verification.json) rebuilt byte-identically. [Final audit](../commentary/audit.json) passed. Checked source hashes, reading copy expansion and contiguous review of 698 entries and 889 slices. [Editorial record](../commentary/editorial-audit.md) and [reading copy](../commentary/reading-after.asm). No toolkit issues found in the [report](toolkit-issues.md).

[Lead history](leads.json) has four verified leads and one unresolved R1-display, with no pending investigation. See [terminal review](redirect/r3-review/handoff.md) for reopening criteria. [Archive options](../archive-options.json) select 14 additional records and omit six identical prior instruction copies. No archive, cleanup or publication performed.

## Round 4 · disassembly · pass-004

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

This map count includes the user's batch exception for exactly [[121596,2]] (physical offset and length), file $1DAFC–$1DAFD in fixed PRG 14, CPU $DAEC–$DAED with slots [null,null,14,15]. The evidence-backed count remains 131086. Independent checks confirmed this was the only gap in pass-003 and within the ten-byte limit. Manual generic Data region 734 has unknown meaning, no label and zero structural confidence. No new proof or reachability claim. R1-display remains unresolved. The [prior review](redirect/r3-review/handoff.md) found that EA EA between RTS and the $DAEE entry could encode a short delay or spacing. All earlier regions and [lead outcomes](leads.json) stand. Reused [scenarios](scenarios.json), including the artificial ending, with 13,003 observed code bytes and 8,614 from unedited routes. No new research or execution.

[Procedure](d4/apply.py) loaded and validated the saved map, used map.annotate and validated again before save and export. [State](state.json), [current export](../maps/current.json) and [checkpoint](../maps/pass-004.json) agree. [Generated source](../generated/pass-004/game.asm) [rebuilt byte-identically](pass-004-verification.json). 21,458 Code, 65,124 Data including the header and exception, 42,608 Image and 1,898 Padding. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Next phase is commentary on pass-004.

|Physical bank|Code|Other classified|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|0|0|8192|0|
|1|619|7573|0|
|2|0|8192|0|
|3|731|7461|0|
|4|0|8192|0|
|5|1349|6843|0|
|6|0|8192|0|
|7|3017|5175|0|
|8|0|8192|0|
|9|728|7464|0|
|10|0|8192|0|
|11|263|7929|0|
|12|0|8192|0|
|13|642|7550|0|
|14|8148|44|0|
|15|5961|2231|0|

## Round 4 · commentary active

Input [pass-004](../maps/pass-004.json). Coverage and the two-byte exception were reported before commentary. Preserve the pass-003 editorial record and reconcile the changed inventory entry with region 734. No new leads.

## Round 4 · commentary complete · redirect closure pending

[Commentary](../commentary/progress.md) on unchanged pass-004 covered all 698 entries and 889 slices. [Audit](../commentary/audit.json) and [verification](../commentary/verification.json) passed. Confirmed the [reading copy](../commentary/reading-after.asm) matches expanded source. The revised note explains region 734. No deferred ranges, new leads or toolkit issues. Redirect limited to checking the existing terminal disposition under the user exception.

## Round 4 · redirect and terminal handoff · pass-004

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Structural evidence covers 131086 bytes. The user's batch exception supplies only [[121596,2]], file $1DAFC–$1DAFD, as Manual Data with unknown meaning. The [closure review](redirect/r4-closure/handoff.md) agrees with the prior rejection. I checked the RTS boundary, the 29 calls past both bytes and the opposing crossing changes in the [audit](redirect/r1-display/audit.txt). These do not distinguish delay from spacing. [R1-display](leads.json) remains unresolved. Four verified leads stand. None ready, no new leads or map changes in redirect.

Validated [state](state.json) and [current map](../maps/current.json) match [pass-004](../maps/pass-004.json) and the frozen commentary inputs. Both [checkpoint](pass-004-verification.json) and [commented source](../commentary/verification.json) rebuilt byte-identically. Repeated the [strict audit](../commentary/audit.json) and checked contiguous review, source hashes and [reading copy](../commentary/reading-after.asm). All 698 regions and 889 slices reviewed. [Editorial conclusions](../commentary/editorial-audit.md). No toolkit issues found in the [report](toolkit-issues.md).

[Archive options](../archive-options.json) preserve the verified Rally Bike profile and fallback record. All 38 Markdown files accounted for under the toolkit selection rules, including 19 extra documents and nine omitted duplicate instruction copies. No archive, cleanup or publication performed.
