# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Disassembly pass 001 — incomplete
ROM classification: 91.50% (239864 / 262160 bytes classified; 22296 bytes unknown).

30076 code, 209788 data including header and CHR. All 639 regions have evidence. Observed instruction bytes 15431 (10327 normal, 5104 additional artificial). No commentary review yet. Exact [gaps](pass1/gaps.txt) in hex file offsets, exclusive ends.

|8 KiB bank|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|150|8042|8192|0|
|PRG 1|562|7126|7688|504|
|PRG 2|726|7310|8036|156|
|PRG 3|2524|4581|7105|1087|
|PRG 4|5166|3026|8192|0|
|PRG 5|2987|2023|5010|3182|
|PRG 6|150|8042|8192|0|
|PRG 7|827|6776|7603|589|
|PRG 8|367|7825|8192|0|
|PRG 9|485|7707|8192|0|
|PRG 10|1444|6374|7818|374|
|PRG 11|2807|1248|4055|4137|
|PRG 12|1314|6772|8086|106|
|PRG 13|0|1677|1677|6515|
|PRG 14|5577|165|5742|2450|
|PRG 15|4990|6|4996|3196|
|CHR 0–15 each|0|8192|8192|0|

No incoming leads. Restored empty state, inspected MMC1 reset $C000 [0,1,14,15], static discover_context 17 candidates before mapper call barriers. RAM vectors $0104/$0314 excluded as ROM execution. [Scenarios](scenarios.json) link bounded aggregate fetch contexts (zero aggregate drops) and [gameplay](gameplay.md). Static [walk](class1.py) combines ordinary and edited contexts, follows direct calls, branches and returning paths with no illegal opcodes or overlaps, skips uncertain fixed-to-low calls except explicit $C082 bank selections. Fixed code views only need upper pair. Scene $1C indexes $C702 PRG and $C0FC/$C2BE setup/update words, common NMI table $C28C. Matching PPU setup or state tests at targets support these handlers. $8946 in 16 KiB bank 2 uses three indexed writer lists. Intervening routines have paired PPU writes and RTS. No inferred execution. Seven exact reset replicas bounded by shared vectors and final MMC1 RTS are conditional high-slot views. [Annotations](map1.py) include patterned non-code checked against references, repeating records, code boundaries and mapper layout. CHR designation follows header and physical pattern storage, no claim every tile is displayed.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) byte-identical, RPC map.validate passed, analysis/state.json saved and maps/current.json exported, frozen maps/pass-001.json and generated/pass-001. No toolkit issues found in [report](toolkit-issues.md).

Handoff to commentary then redirect. Focus on residual PRG 13 near file $1A697 (SEI, controller strobe and APU calls, apparent self-writes $A724 suggest relocation or embedded object), investigate upload/storage before asserting context. Compare $7E2A placeholder reset with other embedded named records and trailers. Investigate $140A6 EA run, race HUD and remaining text/sprite gaps. Direct scene 0 from title froze, use the supported setup route. Title/track to race, pause and edited final circuit and end screens covered. Further ordinary laps have diminished prospects given common code. Pit events, teaching mode and genuine full season transition remain open, inspect $5B/$70 and progression state first.

### Round 1 coordinator
Disassembly initialized from empty state via baseline, output pass-001 as above. No lead IDs consumed or produced. Unique interval count and map digest confirmed. Current phase is commentary on pass-001.

### Round 1 commentary — pass-001

Current-source review complete on unchanged pass-001. All 703 scaffold entries reviewed including uncertainty notes for 64 gaps. No lead IDs consumed or assigned. Fresh commentary verification byte-identical and reading copy refreshed. [Handoff](../commentary/progress.md) and [redirect questions](../commentary/uncertainties.md) cover the raster copy, IRQ, HUD, track records, pit path, pose dispatch and sound. Final editorial acceptance pending. No toolkit issues found in [report](toolkit-issues.md). Next phase is redirect.

### Round 1 redirect — pass-001, R1a in progress

Verified current-source review handoff. Testing [race edits](redirect/R1a/probe.py) and comparing static control flow against the exact 64 gaps. Pose indices 0..$48 end at the first handler. PRG 13 contains separate movement and sprite routines after the sound test, checking embedded data breaks. No map changes.

### Round 1 redirect — R1a complete on pass-001

No incoming IDs. Eight ready [leads](leads.json) R1-pose, R1-objects, R1-copies, R1-screens, R1-race, R1-raster, R1-menus and R1-fields for independent disassembly. Map unchanged at 239864/262160, 22296 unknown. [Findings](redirect/R1a/findings.md) cover 63 gap proposals with explicit limitations, including weak F702 and possible truncated 1B0BD. Isolated RTS 40A6 still ambiguous. [Static verification](redirect/R1a/static.txt) and [artificial fetches](redirect/R1a/hits.txt) available. Reuse service.json addresses with context for 38 new pose instruction roots. Edited pit service and season-ending trophy visited. No toolkit issues found in [report](toolkit-issues.md). Next phase is disassembly.

## Disassembly pass 002 — incomplete
ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

34085 code, 228071 data including header and CHR, 15515 observed instruction bytes. Added 99 regions covering 22292 bytes. The four unknown bytes prevent completion despite rounding. File offsets below include the header.

|8 KiB bank|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|150|8042|8192|0|
|PRG 1|701|7491|8192|0|
|PRG 2|881|7310|8191|1|
|PRG 3|2633|5559|8192|0|
|PRG 4|5166|3026|8192|0|
|PRG 5|3240|4952|8192|0|
|PRG 6|150|8042|8192|0|
|PRG 7|846|7346|8192|0|
|PRG 8|367|7825|8192|0|
|PRG 9|485|7707|8192|0|
|PRG 10|1444|6748|8192|0|
|PRG 11|3431|4761|8192|0|
|PRG 12|1314|6878|8192|0|
|PRG 13|2334|5855|8189|3|
|PRG 14|5678|2514|8192|0|
|PRG 15|5265|2927|8192|0|
|CHR 0–15 each|0|8192|8192|0|

Loaded state on pass-001. Reproduced [redirect checks](redirect/R1a/static.txt) and checked control flow, copies, table readers and boundaries against ROM and saved traces in [annotation script](map2.py). Reused [scenarios](scenarios.json) through edited pit, championship trophy and attempted coaching. Existing natural driving and menus already cover common scene dispatch. No new play needed for the two residual fragments. [Findings](redirect/R1a/findings.md) give detailed hypotheses. Outcomes follow.

- R1-pose verified for 3099 bytes. All 73 words land on handlers or return. B421 consumes negative-Y tuples with 01 stops. [Edited service](redirect/R1a/service.json) adds 38 starts, 84 bytes with [10,11,14,15], zero aggregate drops and intentional detail drops. Remaining additions static.
- R1-objects verified for 6512 bytes. Static embedded bodies at encoded origins [12,13,14,15]. A724 work fields conflict with cartridge writes, so no ordinary execution implied. Actor Y bounds, masked ABDB indexing, A7AF calls and AD8D arc readers separate inline fields. Excludes three unresolved bytes discussed below.
- R1-copies verified for 1924 bytes. Exact fixed-tail duplicate, conditional FED5 view [0,1,0,1]. Placeholder reset, matching 106-EA runs and padded trailers are data.
- R1-screens verified for 3257 bytes. Validated paired six-slot loops, PPU joins and AA5E/AA6A place selection. AF82 decoding from file AFC5 ends at B112 exclusive after 1024 output bytes.
- R1-race verified for 560 bytes. IRQ trampoline at boot, tile writes, phase joins and FB4A twin supported. F702 accepted as static tail jump. F6FF companion branch stub, exact three-byte gap, and seven joins to F763 in adjacent motion path support a register-independent continuation over incidental data.
- R1-raster verified for 2108 bytes. All 16 course lists meet at FF position boundaries. Six gear curves rise to raster storage. [RAM comparison](redirect/R1a/test.log) differs only at self-patched 89. RAM execution counted separately from stored bytes.
- R1-menus verified for 2008 bytes. Confirmed indexed glyph halves, FF text, sprite strides and driver slots from [table aliases](tables1) and ROM.
- R1-fields verified for 2824 bytes. Indexed HUD groups and D74E/D756 directories match repeating fields, FA86 has two identical 13-word groups. Peripheral patterns kept generic.

No unchanged retries. Next phase is full commentary, then redirect. Review only these residuals with new discriminating evidence.

- File $40A6 ($8096, [2,3,14,15]) is 60 between the reset copy RTS and DrawCircuitMap. The only literal JSR $8096 at $C0F3 selects PRG $14 ([8,9,14,15]). The double return at file $7042 has a separately called second RTS. Here stub versus spare data remains unclear. Inspect indirect bank entry conventions or shared stub layout.
- File $1B0BD..$1B0BF inclusive ($B0AD, [12,13,14,15]) reads AD 65 07 after stage selector RTS. A possible LDA $0765 has neither a matching reader in the actor program nor an established continuation into 80 FF 08 and zero/bit-plane runs. Check for a displaced graphics header or a matching program fragment. A 16-byte zero/mask match at $1B0C3 to $25017 alone cannot decide the prefix.

RPC map.validate passed, state saved, current exported and [pass-002](../maps/pass-002.json) [verified byte-identical](pass-002-verification.json). No toolkit issues found in [report](toolkit-issues.md).

### Round 2 commentary — pass-002

[Handoff](../commentary/progress.md) complete for 740 entries including two explained unknowns. Fresh byte-identical rebuild and reading copy refresh passed. No lead IDs consumed or produced. No toolkit issues found in [report](toolkit-issues.md). Next phase is redirect on [four bytes](../commentary/uncertainties.md), $40A6 and $1B0BD..$1B0BF inclusive. Editorial acceptance pending.

### Round 2 redirect — R2a, incomplete

[Review and exact complement](redirect/R2a/review.md), [checks](redirect/R2a/check.txt), [leads](leads.json). Reused pass-002 and its byte-identical rebuild, 34,085 code and 228,071 data. Zero proposed or newly accepted. R2-slot blocked at file $40A6 after comparing switched reset and indirect tables. R2-prefix blocked at $1B0BD..1B0BF inclusive after plane phase and partial program comparison. Four unknown bytes. No ready leads. [Progression](scenarios.json) reviewed through edited championship. No toolkit issues found in [report](toolkit-issues.md). Coordinator rejection review next. Final editorial gate pending.

### Coordinator rejection decision on pass-002

Inspected [R2a review](redirect/R2a/review.md), [primary output](redirect/R2a/check.txt), the test code and current source. Reran the check with identical results. Accept exhaustion on these premises. R2-slot's second 60 sits outside the repeated 150-byte prefix. The direct call with selector $14 uses another bank and the circuit call goes to $8097. The indirect directories also miss the slot. This removes the specific entry arguments without proving non-code. Unlike the accepted F702 join, the isolated return has no matching destination or companion pattern distinguishing it from a spare byte.

For R2-prefix both actor paths return before AD 65 07. A clipped read near related actor fields remains plausible in the embedded program despite the incoherent continuation. The strong adjacent-row changes recur eight bytes apart and shifted plane pairing even lowers first-span mismatch. Neither the later six-byte break nor the short CHR match fixes the start of the first plane or establishes that the prefix is non-code. No header semantics required for generic data, but extending through this boundary would assume away the fragment. No smaller supported split, improved test or actionable lead remains. No further gameplay shortcut discriminates these alternatives. Terminal incomplete classification accepted subject to final editorial and verification checks. Current phase is final acceptance.

### Final commentary acceptance — pass-002

[Editorial review](../commentary/editorial-audit.md) complete. [Audit](../commentary/audit.json) passed with fresh byte-identical verification and refreshed reading copy. All 740 entries and 946 unit records reviewed. No toolkit issues or new leads. R2-slot and R2-prefix remain blocked at the same four bytes. Returning to coordinator.

### Round 2 terminal handoff — incomplete ROM classification

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Percentage rounded. [Pass-002](../maps/pass-002.json) has 34085 code and 228071 data bytes, including CHR and header. 15515 instruction bytes have observed provenance including artificial scenarios. R2-slot at $40A6 and R2-prefix at $1B0BD–$1B0BF inclusive remain unresolved after [rejection review](redirect/R2a/review.md) and coordinator assessment above. No ready [leads](leads.json). All eight R1 proposals produced gains. No additional lead IDs in acceptance.

Store and portable map validators passed. Rechecked identical frozen state, current map and checkpoint, ROM and source hashes, [verification](pass-002-verification.json), [commentary audit](../commentary/audit.json) and exact [reading copy](../commentary/reading-after.asm). [Archive options](../archive-options.json) account for all 18 Markdown files under analysis and commentary by script rules. Five additional final records selected, only three identical older instruction copies explicitly omitted. No archive execution, cleanup or publication. 22G free, 39M scratch. No toolkit issues found in [report](toolkit-issues.md).

### Round 3 disassembly — pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This count includes the user's explicit four-byte exception to structural proof. Evidence supports 262156 bytes, comprising 34085 code (15515 Observed including artificial scenarios) and 228071 data including header and CHR. Manual fallback adds four data bytes for 228075 data total. No new execution or structural evidence.

Before edits, the [state backup](state-before-pass-003.json), current map and [pass-002](../maps/pass-002.json) were identical. Their exact physical complement matched the authorized decimal offset and length pairs [[16550,1],[110781,3]]. Only those ranges received unlabeled Data via map.annotate with Manual provenance, confidence 0 and unknown meaning. [R2a evidence](redirect/R2a/review.md) and [blocked lead assessments](leads.json) stand without retries.

- R2-slot at $40A6 ($8096 in [2,3,14,15]) could be a return stub or spare byte. The direct call selects a different bank.
- R2-prefix at $1B0BD–$1B0BF inclusive ($B0AD–$B0AF in [12,13,14,15]) could be a clipped actor read or graphics prefix. Both preceding paths return and the plane alignment is inconclusive.

Classified/unknown counts are 16/0 for the header and 8192/0 each for physical PRG banks 0–15 and CHR banks 0–15 in 8 KiB units. PRG 2 includes one Manual byte and PRG 13 includes three. All prior regions are unchanged. State validation, save and export passed. State and current map match [pass-003](../maps/pass-003.json) with a [byte-identical rebuild](pass-003-verification.json). [No toolkit issues found](toolkit-issues.md). Next phase is commentary on pass-003.

### Round 3 commentary — pass-003

[Full readability review](../commentary/progress.md) complete across 740 entries. Preserved [round 2](round-2/commentary/progress.md) and reconciled all 946 existing units. R2-slot and R2-prefix remain [unresolved](../commentary/uncertainties.md) despite Manual data treatment by request. Fresh [byte-identical verification](../commentary/verification.json) and [reading copy refresh](../commentary/reading-after.asm) passed. No new leads, deferred ranges or toolkit issues. Final editorial acceptance pending.

### Round 3 terminal redirect — R3a

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

After [commentary](../commentary/progress.md), checked all 740 [pass-003](../maps/pass-003.json) intervals for bounds and overlap. The exact file complement is empty. Counts below are code / data / unknown in physical 8 KiB banks, with CHR images counted as data. Header 0/16/0. CHR 0–15 each 0/8192/0. Total 34085/228075/0.

| PRG | Bytes | PRG | Bytes |
|---:|---:|---:|---:|
| 0 | 150/8042/0 | 8 | 367/7825/0 |
| 1 | 701/7491/0 | 9 | 485/7707/0 |
| 2 | 881/7311/0 | 10 | 1444/6748/0 |
| 3 | 2633/5559/0 | 11 | 3431/4761/0 |
| 4 | 5166/3026/0 | 12 | 1314/6878/0 |
| 5 | 3240/4952/0 | 13 | 2334/5858/0 |
| 6 | 150/8042/0 | 14 | 5678/2514/0 |
| 7 | 846/7346/0 | 15 | 5265/2927/0 |

Only the authorized file offset/length pairs [[16550,1],[110781,3]] count as Manual Data without structural proof. The [R2a review](redirect/R2a/review.md), [checks](redirect/R2a/check.txt) and coordinator decision above still apply. R2-slot and R2-prefix remain blocked. No research reopened or reachability claims changed. [Checklist](scenarios.json) unchanged through edited championship and pit service. Natural season completion remains unconfirmed. No [lead IDs](leads.json) added, updated or ready. No new [toolkit issues](toolkit-issues.md). Disk 22G free, scratch 39M. Final editorial and verification audit next.

### Round 3 final commentary acceptance — pass-003

[Editorial review](../commentary/editorial-audit.md) and [strict audit](../commentary/audit.json) passed for all 740 entries and 946 unit records. Fresh byte-identical rebuild and [reading copy](../commentary/reading-after.asm) confirmed. R2-slot and R2-prefix retain unknown meaning under the user-authorized Manual fallback. No pending editorial work, new leads or toolkit issues. Returning to coordinator.

### Round 3 terminal handoff — accepted with the four-byte exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Pass-003](../maps/pass-003.json) preserves all 738 evidence-backed regions covering 262156 bytes. Only the user-authorized ranges [[16550,1],[110781,3]] are Manual Data with confidence zero. The [prior ambiguity](redirect/R2a/review.md) remains unresolved. R3a consumed and produced no ready [leads](leads.json). No new execution claims.

Validated the store and portable map. Rechecked the original ROM digest, [checkpoint verification](pass-003-verification.json), identical current and frozen maps and state, [strict audit](../commentary/audit.json), [source verification](../commentary/verification.json), unit coverage and [reading copy](../commentary/reading-after.asm). [Archive options](../archive-options.json) retain the exception and verified NES profile. All 24 Markdown paths accounted for under the toolkit selection rules, with eight additional historical records selected and six duplicate instruction copies omitted. No archive, cleanup or publication performed. Disk 22G free and scratch 39M. [No toolkit issues found](toolkit-issues.md).
