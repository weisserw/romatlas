# Disassembly progress

Pass 001 retains one unresolved byte. See the [redirect handoff](redirect/r1-bank/handoff.md) and coordinator review below.

## Round 1 · disassembly active
Input initialized SHA-256 82ca3ebc310e4e969b454731597117805c90a98b01d316b7738b02ba693956e8. No prior checkpoint or leads. Baseline pending.


## Round 1 disassembly · verified incomplete

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

85 Static annotations with structural evidence, 8158 code and 57393 data including Image, Text and Padding. Remaining unknown physical $360F (CPU $B5FF) only. Readability review pending.

|Unit|Code|Data|Unknown|
|---|---:|---:|---:|
|iNES|0|16|0|
|PRG 0|908|7284|0|
|PRG 1|3661|4530|1|
|PRG 2|3589|4603|0|
|PRG 3|0|8192|0|
|CHR 0|0|8192|0|
|CHR 1|0|8192|0|
|CHR 2|0|8192|0|
|CHR 3|0|8192|0|

Loaded empty store, inspected ROM and verified baseline once. Fixed mapper 3 slots [0,1,2,3], CPU minus $7FF0 gives file offset. Static discovery from reset $AEBC (SEI, VBlank waits, RAM initialization), IRQ $B714 (RTI), NMI $B711 (indirect unresolved in initial vector discovery, budget 12000). $B6F0 copies $B70D words to $030B/C selecting $B715 or $B7D4, both save registers and share RTI path. [Decoder](pass1/decode.py) and [closure](pass1/cfg.py) checked toolkit successors, gap boundaries, unexpected instructions, overlaps and sampled starts. [Annotation recipe](pass1/build.py) documents isolated structural entries (APU, PPU, serial writes and hex print) and data consumers. For historical reproduction only, build expects original empty store. All 27 RLE records produce 1024 bytes and abut. Indexed sound patterns, palette, card and text boundaries and planar CHR bank views inspected. No incoming leads.

Residual for redirect: $B5FB..FE is exactly the four CNROM selector values 0..3 accessed by $B5F3. Next $60 lacks direct incoming flow or even little-endian FF B5 word in PRG. $B600 starts coherent shadow restore entry to $B607, followed by serial write family. Assess whether related bank helper contracts independently support a no-op entry at $B5FF or data continuation. Isolated RTS versus literal remains ambiguous. No sampled conflict or runtime lead. Gameplay branches already structurally covered.

[Checklist](scenarios.json) links RAM, frames and trace summaries. Follow parent names from power, save snapshots at endpoints and restore parent on branches, apply listed edits before inputs. [Runner](r1.py) uses pairs of full button sets and frame counts, empty releases, negative signs denote tracing for absolute duration. 100M tick cap and 60s per segment, one boundary operation capped 1000 ticks/500 ms. Clear trace per endpoint. Early raw moves through push and select1 attempted singular button syntax, effectively empty as corrected in checklist. Superseded exploratory traced 100 frames timed out at 82 (30s) and single 1410-frame wait timed out (60s), replaced with windows. Clean [natural](pass1/natural.py) route reached name entry. Separate title delay edits then END cursor shortcut, level 1 and 3 boards, card reveals, completion flags through all three rounds, total and Hall of Fame. No natural win claim. Further mode permutations deferred as same covered graph. Trace detail intentionally discarded (capacity zero), zero aggregate drops, union 1295 instruction starts spanning 2851 bytes including artificial states. New starts per checklist in recorded order are separate from static gains.

Internal map.validate passed, state saved, current exported, stock validate and ca65 byte identity passed [pass-001](pass-001-verification.json) and [baseline](baseline-verification.json). [Toolkit report](toolkit-issues.md) has one confirmed documentation/API mismatch NES-1, no blocker.

## Round 1 · commentary active
Input pass-001, verified identical, no ready leads consumed. Review all 85 regions and explain the isolated gap.

Round 1 commentary completed on unchanged pass-001. [Handoff](../commentary/progress.md) covers 85 classified regions and the gap, 260 units, fresh identical verification and reading copy. No lead IDs consumed or issued. [Question](../commentary/uncertainties.md) concerns a possible null bank helper.

## Round 1 · redirect active
Input pass-001 and current commentary. Investigate the isolated byte and any related or independent structural leads. Final editorial audit pending.

## Round 1 redirect · pass-001 unchanged

[Handoff](redirect/r1-bank/handoff.md) and [rejection review](redirect/r1-bank/review.md). New bank-boundary lead blocked. Indexed, stack, directory and helper-template checks do not distinguish an isolated RTS from a literal at file $360F. No proposals. 65,551 classified, one unknown. Computer level 2 and replay added 239 observed starts including artificial play, cumulative 1,534 starts and 3,405 bytes. NES-1 unchanged. Coordinator review pending.

## Round 1 · coordinator decision and final editorial acceptance underway

I accept [r1-bank](redirect/r1-bank/review.md) as terminal structural exhaustion on pass-001. I checked the [decoder test](redirect/r1-bank/check.py), [results](redirect/r1-bank/result.txt), and the source for LoadScreen, all seven SelectChr calls, the bank helpers, InstallHandler and the six pulls in the completion path. The instruction before the four values already returns. The directory and literal paths support exactly indices 0 through 3. A fifth $60 breaks that sequence. This excludes a fifth identity value without establishing that an unrelated literal cannot follow. The next restore entry requires no prelude. Neither the IRQ vector contract nor the repeated port-write sequences extend to this single byte. Valid RTS behavior on an assumed stack and page alignment each fit without distinguishing the possibilities. No supported computed entry or competing repeated pattern remains to test. The additional Level 2 and replay route covers the missing bank choice. Further gameplay has no identified way to separate these roles. Lead bank-boundary has no actionable proposal. No phase is interrupted or waiting on infrastructure.

## Terminal handoff · round 1 · ROM classification incomplete

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

Final [pass-001](pass-001-verification.json) and [current map](../maps/current.json) match the store and both frozen commentary inputs. Fresh store and map validations passed. The 8,158 code bytes and 57,393 non-code bytes leave only file $360F in PRG 1 unresolved. [Leads](leads.json) retains bank-boundary for future evidence. The rejection review above closes this workflow with zero ready leads. No whole-ROM completion claim.

[Current commentary](../commentary/progress.md), [reading copy](../commentary/reading-after.asm), [audit](../commentary/audit.json) and [verification](../commentary/verification.json) are current. Reviewed all 86 regions including the gap and 260 units covering the image. Verified source digest, source locations, refreshed reading and byte identity against the initialized SHA-256. [Scenarios](scenarios.json) cover all three levels and rounds, totals, Hall of Fame and replay including assisted states. 1,534 sampled instruction starts span 3,405 bytes. [NES-1](toolkit-issues.md) is the sole confirmed protocol issue, worked around with button arrays.

[Selection](../archive-options.json) retains the disassembly summary and redirect plan, review and handoff alongside the default records. Only the local intermediate commentary recipe instructions are marked for omission. No archive, publication or workspace cleanup performed. Disk check showed 24 GiB free, with 4 KiB and 188 KiB in the two reported temporary directories.

## Round 2 disassembly · pass-002 verified under the user exception

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Evidence-backed coverage remains 65,551 bytes (8,158 code and 57,393 non-code). One user-authorized Manual Data byte brings mapped non-code to 57,394. Full coverage depends on this exception.

Verified ROM identity and [pass-001](pass-001-verification.json) hashes. Independently computed the physical complement of the restored store, saved state, current export and pass-001 as exactly `[[13839,1]]` (offset, length), within the ten-byte limit. File [13839,13840) = [$360F,$3610), PRG 1 + $15FF, CPU $B5FF, fixed slots [0,1,2,3]. The [prior review](redirect/r1-bank/review.md) supports four selectors ending at $B5FE and a complete restore entry at $B600. The intervening $60 remains ambiguous between a standalone RTS and a literal. The user authorized generic data of unknown meaning solely here. Applied map.annotate with Manual provenance, zero confidence and no label. No new proof of structure or reachability. Lead bank-boundary remains blocked on its original merits, with no ready proposals. Reused [gameplay](scenarios.json) including assisted play, 1,534 observed starts spanning 3,405 bytes. No new experiments.

|Unit|Static code|Static non-code|Manual data|Unknown|
|---|---:|---:|---:|---:|
|iNES|0|16|0|0|
|PRG 0|908|7284|0|0|
|PRG 1|3661|4530|1|0|
|PRG 2|3589|4603|0|0|
|PRG 3|0|8192|0|0|
|CHR 0, 1, 2, 3 each|0|8192|0|0|

All 85 prior regions preserved. Recounted 86 regions with empty complement. map.validate passed before and after. Saved state and current export match [pass-002](../maps/pass-002.json). Stock checkpoint validation and [byte-identical rebuild](pass-002-verification.json) passed. Input hash unchanged. [NES-1](toolkit-issues.md) unchanged. Hand off pass-002 for full current-source commentary and editorial verification.

## Round 2 commentary · pass-002 verified

[Current-source review](../commentary/progress.md) complete across 86 regions and 260 units. Preserved round 1 before preparation and reconciled the sole manual boundary with its adjacent selector and restore units. The byte remains ambiguous. Fresh byte-identical verification and reading refresh passed. No deferred readability ranges or new leads. Ready for redirect, with final editorial acceptance pending.

## Round 2 redirect · pass-002 unchanged

[Closure handoff](redirect/r2-closure/handoff.md) verified the ROM digest, saved state, current map and pass-002 agreement. The 86 contiguous regions cover 65,552 bytes with zero unknown. All 85 prior Static regions match pass-001. Full coverage relies on one user-authorized Manual Data byte at file $360F. [Lead](leads.json) bank-boundary updated, still blocked on evidence. No new or ready leads, research retries or redirect proposals. Input and output pass-002. Ready for coordinator editorial acceptance and audit.

## Terminal handoff · round 2 · pass-002 accepted under the user exception

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

The [disassembly result](pass2.md) separates 65,551 evidence-backed bytes from the one Manual Data byte at decimal [13839,13840). The user authorized only this exception to proof. The $60 at CPU $B5FF could be an isolated RTS or a literal. Four identity values end immediately before it and the restore code begins immediately after it. Neither neighbor establishes its role. I accept the [closure](redirect/r2-closure/handoff.md) on the unchanged [review](redirect/r1-bank/review.md) and selector results. No ready leads consumed or produced. [Bank-boundary](leads.json) remains unresolved on evidence. No further research scheduled.

[Pass-002 verification](pass-002-verification.json) and [current map](../maps/current.json) agree with the store and frozen commentary references. Store and map validation passed again. [Final commentary](../commentary/progress.md) covers 86 regions and 260 units. The [strict audit](../commentary/audit.json) passed with a fresh [byte-identical rebuild](../commentary/verification.json) and updated [reading copy](../commentary/reading-after.asm). Input SHA-256 remains 82ca3ebc310e4e969b454731597117805c90a98b01d316b7738b02ba693956e8.

[Archive options](../archive-options.json) preserve the game profile, exception, round 1 conclusions and new handoffs. Only historical setup instructions and the intermediate recipe README are selected for omission. The [toolkit report](toolkit-issues.md) retains one confirmed controller protocol mismatch, NES-1, with a working button-array workaround and no blocker. At handoff 24 GiB free and 4 KiB in /tmp/r1nes. No archive, cleanup or publication performed.
