# Disassembly progress

The [terminal handoff](#terminal-handoff) summarizes the verified pass-002 result. Earlier entries record the state at each checkpoint.

## Round 1 — disassembly in progress

Input is the initialized NES workspace, no checkpoint or incoming leads. Coordinator confirmed baseline absent.

### D1 working record
Baseline inspect and verify succeeded ([report](baseline-verification.json)). Mapper 4, 16 × 8 KiB PRG and 128 KiB CHR. Local title Roundball. Natural tournament through regular play and pause, artificial period/score shortcuts to all three win screens, stats and menu return. Trace roots are preserved in d1/*.json with exact physical offsets, aliases and banks. Static work combines these with vectors, bank-switch gates, indexed handlers and table inspection. Review underway before first map write.

### D1 handoff — pass-001 (incomplete)

[Baseline verification](baseline-verification.json) and [pass-001 verification](pass-001-verification.json) both byte-identical. map.validate, save, export and CLI validation succeeded. [State](state.json), [current](../maps/current.json), [checkpoint](../maps/pass-001.json) identical SHA-256 9ab27945d35ad2dbc040b7bb207eac630f1dedcbe43d24ec8bbbb0e002be41db. [Source](../generated/pass-001/game.asm). Original ROM SHA-256 matches workspace. Incoming leads empty. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Scenarios](scenarios.json) and [gameplay](gameplay.md) give input schedules, [local evidence](d1/) and per-route gains. Port 1 tournament shootout, regular 2-on-2, defense and pause yielded 5,249 distinct natural instruction starts. Shortcuts forced game expiry, points and later result selectors. Victory and password screens, championship, stats and menu return brought the mapped sample to 5,779 starts including 1,207 artificial-only bytes. Coverage is sampled. Frame details deliberately discarded at capacity zero, aggregate drops zero. A 100-frame traced startup timed out at 30 seconds, replaced by short windows. A first provisional edit at court hit NMI before STA, assertion stopped that run. Successful patch helper advances 60 operations before editing the field2 snapshot. Supplemental result-branch and $04B0 handshake probes after checkpoint reached 6,125 cumulative starts, with $C674 taking distinct paths as predicted. These additional starts retain existing Static annotations where applicable. No evidence of separate credits after the win sequence. Repeat games unlikely to clarify the three residual bytes.

Only unresolved file interval [0x1FF64,0x1FF67), PRG 15, CPU $FF54–56. AA 68 40 exactly duplicates the last three bytes of the immediately preceding interrupt exit. Its TXA counterpart at entry normally requires PLA before TAX here. No fallthrough from RTI or direct dispatch found. Could be a partial stale exit, another entry with stacked A and X already in A, or non-code before the sparse tail. Redirect should compare the family of IRQ/NMI exits, caller stack contracts and physical tail patterns across pairs to test whether a structural interpretation distinguishes those three bytes. Ordinary gameplay route unresolved. Commentary and independent structural review remain open.
ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

Incomplete. Code 46445, data including CHR and header 215712. Evidence on all 799 mapped regions, 12750 code bytes marked Observed. Physical unknown 0x1ff64,0x1ff65,0x1ff66

|Page|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|header|0|16|16|0|
|PRG0|5758|2434|8192|0|
|PRG1|5020|3172|8192|0|
|PRG2|593|7599|8192|0|
|PRG3|2133|6059|8192|0|
|PRG4|6206|1986|8192|0|
|PRG5|6115|2077|8192|0|
|PRG6|7726|466|8192|0|
|PRG7|1518|6674|8192|0|
|PRG8|343|7849|8192|0|
|PRG9|0|8192|8192|0|
|PRG10|0|8192|8192|0|
|PRG11|0|8192|8192|0|
|PRG12|0|8192|8192|0|
|PRG13|0|8192|8192|0|
|PRG14|3593|4599|8192|0|
|PRG15|7440|749|8189|3|
|CHR0|0|8192|8192|0|
|CHR1|0|8192|8192|0|
|CHR2|0|8192|8192|0|
|CHR3|0|8192|8192|0|
|CHR4|0|8192|8192|0|
|CHR5|0|8192|8192|0|
|CHR6|0|8192|8192|0|
|CHR7|0|8192|8192|0|
|CHR8|0|8192|8192|0|
|CHR9|0|8192|8192|0|
|CHR10|0|8192|8192|0|
|CHR11|0|8192|8192|0|
|CHR12|0|8192|8192|0|
|CHR13|0|8192|8192|0|
|CHR14|0|8192|8192|0|
|CHR15|0|8192|8192|0|

## Round 1 — commentary in progress

Input pass-001. No lead IDs consumed or produced in D1. Review the entire classified source.

### C1 handoff — pass-001

[Commentary](../commentary/progress.md) complete on current source. [Review](../commentary/review.json) covers 800 regions with 995 unit fragments. [Rebuild](../commentary/verification.json) byte-identical to the unchanged input and [reading copy](../commentary/reading-after.asm) refreshed. Map and state SHA-256 still 9ab27945d35ad2dbc040b7bb207eac630f1dedcbe43d24ec8bbbb0e002be41db. No new runtime inputs, lead IDs or structural edits. No deferred readability ranges. Editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

PRG 0/1 includes offense, defense and fixed-point arithmetic, 2/3 projection and screens, 4/5 shot resolution and animation, 6/7 menus, 8/9 music reader and events. The remaining pages include samples and fixed services such as password generation, clocks and split handlers. [Uncertainties](../commentary/uncertainties.md) separate inferred setting names and game meanings from observed mechanics. D1 counts unchanged at 46,445 code, 215,712 data and 3 unknown. Redirect should test the independent stack precondition or non-code interpretation at fixed PRG 15 file [0x1ff64,0x1ff67), CPU $FF54–56, against the paired exit sequences and actual transfer mechanisms. The preceding TitleBottomSplit finishes with RTI.

## Round 1 — redirect in progress

Input pass-001 with C1 verified commentary. No outstanding lead IDs. Review the three-byte residual and C1 questions.

### R1 handoff — pass-001 (incomplete)

Input state and checkpoint SHA-256 9ab27945d35ad2dbc040b7bb207eac630f1dedcbe43d24ec8bbbb0e002be41db. [R1-IRQ-SUFFIX](leads.json) added and ready. [Review](redirect/r1-irq/review.md) narrows the proposed claim to a Static interrupt restore fragment, using all 24 matching exits, stack paths from both dispatchers and aligned sparse bank tails. No separate entry or reachability established. Exact sole gap [0x1ff64,0x1ff67), fixed PRG 15 $FF54–56. Proposed 3, accepted 0. Map unchanged, D1 bank counts and verification stand. No new runtime inputs. [Gameplay checklist](scenarios.json) reviewed through championship and menu return. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Disk 21 GiB free, existing scratch 11 MiB.

## Round 2 — disassembly in progress

Input pass-001 and R1-IRQ-SUFFIX for independent review. Preserve C1 for the commentary worker.

### D2 handoff — pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Structural classification complete. Code 46,448, data including header and CHR 215,712. All 800 regions have evidence. Observed code unchanged at 12,750 bytes. Reused D1 [scenarios](scenarios.json) through championship, stats and menu return. No new emulator inputs, patches or execution claims.

[R1-IRQ-SUFFIX](leads.json) verified, +3 Static Code at file [0x1FF64,0x1FF67), PRG 15 $FF54–56 [null,null,14,15]. [Independent check](d2/check.py) and [results](d2/check.txt) against pass-001 show every other PRG copy of TAX / PLA / RTI ends one of 24 aligned PLA / TAX / PLA / RTI exits. Both vector dispatchers push A then X. [Stack paths](redirect/r1-irq/constraints.txt) support the intermediate state after the first PLA. A holds interrupted X above a stack containing saved A then the hardware frame. The paired 58-byte title splits differ only in four immediates. [menu2](d1/menu2.json) sampled each instruction at $FF50–53 under two lower mappings. The exact adjacent copy uniquely repeats three distinct consecutive single-byte instructions in the D1 graph. Repeated triples alone also occur in data. The sparse tail columns vary and neither require this repeat nor explain its precise match to the neighboring exit and stack contract. This supports a restore fragment even if left by an earlier layout. RTI prevents fallthrough and ordinary dispatch lacks the initial pull here. No separate entry, use or original layout established. Reopen only on contrary structure or supported new transfer evidence.

[Map update](d2/apply.py) preserved all prior regions and added id 800. Validation, save, export and [byte-identical verification](pass-002-verification.json) succeeded. [State](state.json), [current](../maps/current.json) and [checkpoint](../maps/pass-002.json) SHA-256 40dc2b6d5360a47b6c9f00824f0b7d9f15d3b8054b7c941a9f8c58ad71ebcf33. [Source](../generated/pass-002/game.asm) ready for full current commentary review including InterruptRestoreFragment. C1 unchanged. Editorial audit remains pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Disk 21 GiB free, 11 MiB scratch.

|Page|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|header|0|16|16|0|
|PRG0|5758|2434|8192|0|
|PRG1|5020|3172|8192|0|
|PRG2|593|7599|8192|0|
|PRG3|2133|6059|8192|0|
|PRG4|6206|1986|8192|0|
|PRG5|6115|2077|8192|0|
|PRG6|7726|466|8192|0|
|PRG7|1518|6674|8192|0|
|PRG8|343|7849|8192|0|
|PRG9|0|8192|8192|0|
|PRG10|0|8192|8192|0|
|PRG11|0|8192|8192|0|
|PRG12|0|8192|8192|0|
|PRG13|0|8192|8192|0|
|PRG14|3593|4599|8192|0|
|PRG15|7443|749|8192|0|
|CHR0|0|8192|8192|0|
|CHR1|0|8192|8192|0|
|CHR2|0|8192|8192|0|
|CHR3|0|8192|8192|0|
|CHR4|0|8192|8192|0|
|CHR5|0|8192|8192|0|
|CHR6|0|8192|8192|0|
|CHR7|0|8192|8192|0|
|CHR8|0|8192|8192|0|
|CHR9|0|8192|8192|0|
|CHR10|0|8192|8192|0|
|CHR11|0|8192|8192|0|
|CHR12|0|8192|8192|0|
|CHR13|0|8192|8192|0|
|CHR14|0|8192|8192|0|
|CHR15|0|8192|8192|0|

## Round 2 — commentary in progress

Input pass-002. D2 accepted R1-IRQ-SUFFIX. Preserve C1 under analysis/round-1 and transfer sound review credit.

### C2 handoff — pass-002

[Full current commentary](../commentary/progress.md) reviewed across 800 regions and 995 unit fragments. Entire [C1 tree](round-1/commentary/) preserved. InterruptRestoreFragment explains the saved-register contract and lack of fallthrough. Separate reachability remains unproven. No deferred source or new structural questions. [Byte-identical verification](../commentary/verification.json) passed, [reading copy](../commentary/reading-after.asm) refreshed and checked. Frozen map and state match D2. Editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 — redirect in progress

Input pass-002 and verified C2. No unresolved lead IDs from R1. Confirm closure against current source.

### R2 handoff — pass-002 and C2

[Review](redirect/r2-menu/review.md) · [results](redirect/r2-menu/check.txt) · [leads](leads.json). State matches current and pass-002, SHA-256 40dc2b6d5360a47b6c9f00824f0b7d9f15d3b8054b7c941a9f8c58ad71ebcf33. Empty complement across 800 spans. 3,466 direct transfers plus 46 bank gates agree with mapped starts. No new execution. Zero bytes proposed or accepted here, no ready leads. Decoded menu records resolve STEALS and OUTS labels. A 3 ON 3 string lacks a matching selector path from the displayed defaults even allowing adapter choices. Send menu clarifications to editorial acceptance. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 — final editorial acceptance in progress

Input pass-002 and C2. R2 produced no lead IDs. Apply R2 menu findings and review targeted naming, explanation and inventory issues before audit.

### Final editorial acceptance handoff — pass-002

[Editorial review](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed. 800 regions, 998 unit fragments, 262,160 bytes covered. Fresh byte-identical verification and refreshed [reading copy](../commentary/reading-after.asm) checked. [Progress](../commentary/progress.md) records final source hash. R2 menu findings applied. No deferred editorial work or new structural questions. [Limitations](../commentary/uncertainties.md) include the third team size text, interrupt entry and fine data boundaries. No additional execution. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Terminal handoff

Round 2 completed after [R2](redirect/r2-menu/review.md) and [editorial acceptance](../commentary/editorial-audit.md). No outstanding [leads](leads.json). [R1-IRQ-SUFFIX](redirect/r1-irq/review.md) was accepted in D2 solely as a static restore fragment. No independent execution established.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Pass-002](../maps/pass-002.json) and [verification](pass-002-verification.json) are final. Coordinator independently validated store and map, matched current and frozen versions to the checkpoint, and checked all 800 intervals for exact coverage and evidence. Of 46,448 code bytes, 12,750 carry Observed provenance and 33,698 Static. Data includes 84,640 non-image bytes and 131,072 image bytes. [Scenarios](scenarios.json) include artificial progression through the championship. Full tournament play and password entry were not tested end to end.

[Source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), [review](../commentary/review.json), [audit](../commentary/audit.json) and [verification](../commentary/verification.json) checked against current hashes and inventory. Byte-identical, 998 reviewed fragments. [Limits](../commentary/uncertainties.md) remain on gameplay meanings and reachability. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) preserve both redirect plans and reviews plus C1 findings. D1 working extracts appear verbatim above and the three prior instruction copies match the current templates. These duplicates alone are listed for omission. All additional Markdown accounted for under scripts/archive.py. [US metadata](gameplay.md) checked. No archive, cleanup or publication performed. At handoff 21 GiB free and 11 MiB scratch.
