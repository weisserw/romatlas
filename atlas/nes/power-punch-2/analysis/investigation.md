# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Disassembly 001 · initial structural pass

No incoming leads. [Pass 001 map](../maps/pass-001.json), [verification](pass-001-verification.json), [scenarios](scenarios.json), [gameplay](gameplay.md), [toolkit report](toolkit-issues.md). The exact bank counts and verification are appended below.

* **Vectors and resident paths verified.** Physical $2000A..$2000F vectors select $E0E0, $E000, $E0EB. Static-only discovery of these with reset [0,1,14,15] and interrupts [?,?,?,15] returned 18 candidates including the two indirect handler stops. $E02B writes MMC3 registers, $E0FA selects R7 in mode 1, $E10D R6, $E117 CHR selector. [Boot](boot.json) confirms slot transitions. Bank 15 at $E000 is invariant. Mode 1 anchors 14 at $8000 and R7 at $A000, R6 at $C000. The view arrays assert only slots needed for instruction identity. R6 sample/data switches do not supply additional code aliases. [Graph](graph.py) follows direct branches, local calls, resident targets and explicit cross-bank roots separately, tested against saved context roots. $E120..$E197 wrappers save and restore R7 for sound, scene changes and interludes. Title 0, menu 2, campaign 9, audio 13 and resident code refer to one another through those selectors. $5A/$5C vector installs resolve IRQ phases including $8259→$833F, $858E→$835A, nested $83B9 spin and $83FE. $842A is a separate exactly self-addressed JMP loop between IRQ return and PPU synchronization. No entry asserted.
* **Dispatch and records verified.** Transfer roles via $E205/$E211 select $E299, $E2BB and $E30B from $E226. $F07B/$F08D and $FCDD/$FD24 select handler words $F033..50 and $FD27..86. Pointer hypotheses checked against operand consumption, branching to shared continuations, termination and carry conventions. $F503 uses split words at $F48D/$F491 and $F514. $8BC0 dispatches through $04/05 from split tables $8BD9/$8BE3. $F76C→$F85B dereferences opponent records, $F7FA installs +26 for $FF43. Actor code around those targets updates $0389..8D and returns carry, including auxiliary tests at bank 3 $BC0A and bank 12 $B53F. These are structural inferences, not claims every selector executed.
* **Data review verified.** [Annotation plan](annotate1.py) documents exact physical splits. Inspected indexed references, text and palette consumers, actor pointers, repeated mixed record shapes and a [candidate scan](scan.py) of remaining gaps for embedded routines. Long actor regions contain pointer runs, repeated fields, tile grids and scripts. They exclude localized callback islands and repeated bank-tail text. No single format asserted. $F1EE programs DMC at $4010/$4013, R6 then $4012 with three four-byte records at $F230. Sample starts and lengths match packed runs between aligned copyright fragments. Bank 11 +$1D41 standalone $1F between DMC and copyright is non-code by bounded placement, meaning unresolved. The 32 physical CHR slices come directly from iNES and MMC3 pattern addressing. No evidence conflict with sampled instruction roots.
* **Open for redirect.** File $006B4..$006B6 in bank 0, $A6A4, lies precisely between workout RTS and $A6A7 menu entry. JMP ($0004) resembles $8BC0 and $F514 but direct JSR/JMP sweep found no local use. Compare their distinct callers, record bounds and any $04/$05 preparations in workout code to decide if the established convention and exact gap support a static trampoline. File $1E0AD in bank 15, $E09D, is $40 after reset loop JMP, before $E09E RAM initialization. No direct word address in PRG. A possible empty RTI still lacks a specific handler contract. Inspect vector installation ordering, interrupt state before writes and reset layout for independent discrimination from a one-byte constant or alignment. No natural reachability prerequisite. These questions need inference beyond direct discovery and ordinary play. No unchanged replay suggested.

### Pass 001 · verified, incomplete

ROM classification: 100.00% (393228 / 393232 bytes classified; 4 bytes unknown).

22,375 code bytes and 370,853 data bytes including header and images. All 256 internal regions have structural evidence, Static. No prior leads. File $006B4–006B6 and $1E0AD unresolved despite rounded percentage. See [investigation](investigation.md) for evidence and tests. Full commentary review pending. [Scenarios](scenarios.json) cover ordinary menu, password, training, sparring and live first bout, artificial later leagues, boss and belt victory. [Counts](pass1-counts.txt) list sampled instruction starts and incremental gains by trace, 3,362 unique starts spanning 6,976 instruction bytes across both route classes. Natural replay by itself accounts for the first seven count rows. No conflicts or aggregate drops, detailed events intentionally discarded. [Toolkit report](toolkit-issues.md) has one confirmed controller API/documentation mismatch, no blockers.

map.validate succeeded. Internal state, current export and [checkpoint map](../maps/pass-001.json) agree. [Rebuild](pass-001-verification.json) byte-identical with workspace SHA-256. Header 16/16 data, CHR slices 0–31 each 8192/8192 image, zero unknown.

|PRG 8 KiB|Code|Data|Classified|Unknown|
|---|---|---|---|---|
| 0 | 2825 | 5364 | 8189 | 3 |
| 1 | 225 | 7967 | 8192 | 0 |
| 2 | 1760 | 6432 | 8192 | 0 |
| 3 | 246 | 7946 | 8192 | 0 |
| 4 | 79 | 8113 | 8192 | 0 |
| 5 | 58 | 8134 | 8192 | 0 |
| 6 | 34 | 8158 | 8192 | 0 |
| 7 | 54 | 8138 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 1078 | 7114 | 8192 | 0 |
| 10 | 29 | 8163 | 8192 | 0 |
| 11 | 96 | 8096 | 8192 | 0 |
| 12 | 192 | 8000 | 8192 | 0 |
| 13 | 1450 | 6742 | 8192 | 0 |
| 14 | 6534 | 1658 | 8192 | 0 |
| 15 | 7715 | 476 | 8191 | 1 |

### Pass 002 · verified, incomplete

ROM classification: 100.00% (393231 / 393232 bytes classified; 1 bytes unknown).

22,378 code and 370,853 data bytes across 257 Static regions with evidence. All prior regions unchanged. Internal state matches current export and [pass-002](../maps/pass-002.json). map.validate succeeded and [rebuild](pass-002-verification.json) was byte-identical to workspace SHA-256.

[R1-WORK-JUMP](leads.json) verified, +3 Code at file $006B4–006B6, bank 0 $A6A4 [14,0,?,15]. Reproduced [scan](redirect/r1/check.txt) against pass-001 before annotation. OfferWorkout selects TitleBank 0 via $E0FA (R7, mode 1). Workout's JSR at $A653 fixes menu start $A6A7 independently of RTS at $A6A3. analysis.decode finds exactly one terminal indirect jump, no resolved successor. Both other PRG copies immediately follow RTS and have split pointer writers and JSRs ($8BC0, $F514). This shared placement and stack contract favor a helper over an isolated record with no matching table or indexing. No entry, callback or execution inferred. Commentary should refresh region 257 JumpViaWorkPointer.

Only $1E0AD remains, bank 15 $E09D [?,?,?,15]. [Interrupt review](redirect/r1/review.md) leaves an unused RTI hypothesis and a literal or separator equally unanchored. No smaller slice. Revisit with evidence of a stack-compatible installer or layout rule. No useful forced execution or gameplay retry. Reused [scenarios](scenarios.json) through ordinary workout and first bout, artificial league changes, championship, [credits and TKO](redirect/r1/milestones.md). No new fetch observations. [Pass 001 sample](pass1-counts.txt) separately covers 6,976 instruction bytes. [Toolkit report](toolkit-issues.md) retains NES-01 controller input mismatch, no new findings.

Header 16/16 data. CHR banks 0–31 each 8192/8192 image. Zero unknown in both.

|PRG|Code|Data|Classified|Unknown|
|---|---|---|---|---|
|0|2828|5364|8192|0|
|1|225|7967|8192|0|
|2|1760|6432|8192|0|
|3|246|7946|8192|0|
|4|79|8113|8192|0|
|5|58|8134|8192|0|
|6|34|8158|8192|0|
|7|54|8138|8192|0|
|8|0|8192|8192|0|
|9|1078|7114|8192|0|
|10|29|8163|8192|0|
|11|96|8096|8192|0|
|12|192|8000|8192|0|
|13|1450|6742|8192|0|
|14|6534|1658|8192|0|
|15|7715|476|8191|1|

## Round 3 · Disassembly pass-003

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

Complete under the user’s explicit exception. The pass-002 physical complement was exactly `[[123053,1]]` (offset, length). Region 258 alone adds generic Data with Manual provenance at file $1E0AD–$1E0AD, PRG 15 $E09D [?,?,?,15]. The reset jump and InitializeRam bound the byte. [Prior review](redirect/r2/review.md) found no handler installation or spacing rule to distinguish a detached RTI from a literal or separator. Meaning and reachability remain unknown. Confidence 0.5 records the ambiguity. No new gameplay or research. [Lead outcomes](leads.json) unchanged.

Every PRG bank 0–15 and CHR slice 0–31 has 8,192 classified and zero unknown bytes. The header has 16 classified and zero unknown. PRG 15 now has 7,715 code and 477 data bytes. All 257 Static regions remain unchanged. State and current export match the validated [checkpoint](../maps/pass-003.json). [Rebuild](pass-003-verification.json) was byte-identical. [NES-01](toolkit-issues.md) remains nonblocking. The [previous handoff](handoff.md) and its editorial acceptance cover pass-002.

[Pass-003 handoff](pass-003.md)

## Round 3 · Redirect closure

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

Sorted all 258 [pass-003 regions](../maps/pass-003.json) and verified contiguous coverage without overlaps. Unknown complement `[]`. The map, source and ROM hashes match the byte-identical [disassembly](pass-003-verification.json) and [commentary](../commentary/verification.json) checks.

[Lead history](leads.json) retains R1-WORK-JUMP as verified. No added, updated or ready leads. Only the user-authorized Manual Data byte at [file $1E0AD, PRG 15 $E09D](../commentary/source/game.asm#L9214) changed. The [prior review](redirect/r2/review.md) still leaves a detached RTI, literal or spacer plausible. Meaning and reachability remain open. The [other uncertainties](../commentary/uncertainties.md) concern classified regions and supply no new structural evidence. Closure only, with no gameplay, further research or classification changes. Ready for editorial audit.
