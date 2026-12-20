# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · Disassembly active

Input is the initialized empty store, no predecessor checkpoint or leads. Baseline pending.

## Pass 001 · Incomplete

Baseline and [pass-001](pass-001-verification.json) verified byte-identical, internal validation, save and portable export succeeded. [Ledger and unknowns](investigation.md) · [routes](scenarios.json) · [toolkit issues](toolkit-issues.md) one missing feature NES-01, no blocker. No inherited leads. Static claims only. [Room sample](play1.json) corroborates graph. Ordinary elevator, hall and robot room followed by artificial late tower, final room and score screen. Next commentary then redirect on duplicate fragment and short gaps.

ROM classification: 99.79% (130817 / 131088 bytes classified; 271 bytes unknown).
129 regions with evidence. Header 16 Data. PRG 8 KiB bank counts follow. Each of eight CHR 8 KiB banks has 8192 Image bytes and zero Code or unknown bytes.

Bank | Code | Data | Unknown
---|---:|---:|---:
0 | 6496 | 1694 | 2
1 | 4462 | 3727 | 3
2 | 6456 | 1735 | 1
3 | 6857 | 1326 | 9
4 | 1925 | 6266 | 1
5 | 1261 | 6930 | 1
6 | 1049 | 6889 | 254
7 | 0 | 8192 | 0

Totals 28506 Code, 36775 Data, 65536 Image.
$180–$180 $733–$733 $32A5–$32A5 $32FB–$32FC $50C3–$50C3 $6B4D–$6B4D $6E81–$6E81 $6ED6–$6ED6 $6FC8–$6FC8 $7D61–$7D65 $818C–$818C $B1B4–$B1B4 $D2FE–$D3FB 

### Pass 001 boundary correction · current handoff

[pass-001a](pass-001a-verification.json) supersedes the provisional count above. Recounting the $831A copy excludes $58, an isolated EA between final JMP and initialization image. Removed and reannotated InitialValues at file $59..12E. The last copied byte $180 may be a separate variable following the RAM helpers. Validate/save/export succeeded and rebuild was byte-identical. [Execution sample](play1.json) contains 798 ROM starts, 18 other identities. [Toolkit report](toolkit-issues.md) NES-01 only. Incomplete.

ROM classification: 99.79% (130816 / 131088 bytes classified; 272 bytes unknown).
129 regions with evidence. Header 16 Data. PRG 8 KiB bank counts follow. Each of eight CHR 8 KiB banks has 8192 Image bytes and zero Code or unknown bytes.

Bank | Code | Data | Unknown
---|---:|---:|---:
0 | 6496 | 1693 | 3
1 | 4462 | 3727 | 3
2 | 6456 | 1735 | 1
3 | 6857 | 1326 | 9
4 | 1925 | 6266 | 1
5 | 1261 | 6930 | 1
6 | 1049 | 6889 | 254
7 | 0 | 8192 | 0

Totals 28506 Code, 36774 Data, 65536 Image.
$58–$58 $180–$180 $733–$733 $32A5–$32A5 $32FB–$32FC $50C3–$50C3 $6B4D–$6B4D $6E81–$6E81 $6ED6–$6ED6 $6FC8–$6FC8 $7D61–$7D65 $818C–$818C $B1B4–$B1B4 $D2FE–$D3FB 


## Round 1 · Commentary active

Input pass-001a, current map digest matches verification. Disassembly consumed and produced no ready lead IDs. Residual questions in [ledger](investigation.md).

## Round 1 · Redirect active

[Commentary](../commentary/progress.md) on pass-001a verified byte-identical, frozen inputs match, 143 regions and 805 units reviewed. No ready IDs inherited. See [questions](../commentary/uncertainties.md).

## Round 1 · Redirect handoff and round 2 disassembly active

[Review and changed methods](redirect/r1/review.md) on pass-001a, unchanged map. No incoming IDs. R1-copy, R1-overlay, R1-check, R1-audio, R1-sprite, R1-separators and R1-reflect propose 270 bytes for independent evaluation. Two isolated returns remain contested. Inventory exercised.

## Pass 002 · Incomplete

Resumed pass-001a. [Lead history](leads.json) · [independent checks and annotations](pass2.py) · [redirect evidence](redirect/r1/review.md). Reproduced check.txt exactly before edits. Verified all seven Static leads, +270 bytes. No natural reachability claims or additional execution. Reused [scenarios](scenarios.json) including ordinary inventory and artificial late tower, control room and ending. [Prior sample](play1.json) 798 ROM starts and 18 other identities. No mechanism tying additional play to the two residuals.

* R1-check $733, $B1B4, $6E81, $6ED6, $6FC8 and R1-audio $32A5 are six one-byte BRKs confirmed in decode and regenerated assembly. Actor invalid index calls L DebugMode load ending in zero, copied exactly with nearby code in H. Count below $22, wrong sign before or after addition and assignment mismatch isolate the three reward zeros on failure. SEC/SBC #1, CLC/ROL maps $81 and $0D to word $B168 targeting $B295, a zero between routines consistent with the diagnostic convention despite only 0/3 in sampled streams. Both IRQ exits RTI. Stacked PC+2 skips the next opcode, so no ordinary continuation inferred.
* R1-overlay H $D2FE..D3FB data. Match to L starts inside inset array at $D29A in H and BEQ at file $D3F5 points to room words selected via $D3EC, replacing L JSR. Outbound jumps into packed material contradict coherent H implementation. R1-copy $180 initializes $7476 from final byte before clear starts at $7477. R1-sprite $7D61..65 matches five group fields including active flag and frame $97 set in scene. No confirmed display of this record.
* R1-separators $58 and $32FB..FC data after JMP and RTS preceding independently bounded $8049 and $B2ED images. R1-reflect $818C FF between RTS and exact 256-byte reflection permutation, consistent predecessor outside indexed extent. No alignment claim.

Remaining L $D0B3 follows converged RTS, L $EB3D follows unconditional JMP. Both could be redundant epilogues, callable empty handlers or isolated data. No decisive entry or repeatable data context. Literal at file $3110 straddles instructions. Reopen with independent indirect dispatch or stack evidence, not forced returns. Next commentary refresh from [checkpoint](pass-002-verification.json), especially six BRKs and MusicCommands. Existing commentary untouched. Internal validate, save and export succeeded. Byte-identical rebuild. [Toolkit issues](toolkit-issues.md) NES-01 missing cartridge RAM write support only, no blocker. Disk 24G free and scratch 1.1M before and after.

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).
141 regions with evidence. Header 16 Data. PRG 8 KiB bank counts follow. Each of eight CHR 8 KiB banks has 8192 Image bytes and zero Code or unknown bytes.

Bank | Code | Data | Unknown
---|---:|---:|---:
0 | 6497 | 1695 | 0
1 | 4463 | 3729 | 0
2 | 6456 | 1735 | 1
3 | 6860 | 1331 | 1
4 | 1925 | 6267 | 0
5 | 1262 | 6930 | 0
6 | 1049 | 7143 | 0
7 | 0 | 8192 | 0

Totals 28512 Code, 37038 Data, 65536 Image.
$50C3–$50C3 $6B4D–$6B4D 

## Round 2 · Commentary active

Pass-002 current map matches checkpoint. Seven leads accepted, none produced. Preserve round 1 baseline and commentary.

## Round 2 · Redirect active

[Commentary](../commentary/progress.md) pass-002 verified byte-identical with 143 regions and 819 units reviewed. No new ready IDs. Check residual RTS interpretations against independently anchored controls and indirect addressing.

## Round 2 · Redirect r2 incomplete

Pass-002 [ledger](redirect/r2/ledger.txt) and [rejection review](redirect/r2/review.md) compare all adjacent mapped JMP/RTS and RTS/RTS controls, split and adjacent dispatch words, copied bridges and stack exits. Physical $50C3 and $6B4D remain ambiguous, two unknown, zero proposed or accepted this phase. No ready leads after reviewing progression and remaining questions. Coordinator review pending. [Toolkit](toolkit-issues.md) one missing feature NES-01, no blockers.

## Coordinator rejection review · pass-002

Reproduced the [ledger](redirect/r2/ledger.txt) from the current map and input. Inspected the [review](redirect/r2/review.md), the four indirect jumps, control slots EndCommand and IdleActor, bridge bytes, and both local exit sequences. At file $50C3 the facing checks converge one byte earlier and the apparent word at $3110 belongs to music cursor instructions. At $6B4D the unconditional loop jump and RequireDigit stack discard have determined continuations elsewhere. The 15 directly targeted and two dispatch-supported comparison returns show empty handlers are possible, without demonstrating a repeated spare trailer convention. These one-byte gaps do not inherit the copy boundary evidence for EA or the diagnostic checks for BRK. Neither a static code role nor a data pattern discriminates the alternatives. No natural caller requirement, and no justified further test on the present evidence. Accept terminal incomplete pending editorial verification. No outstanding ready IDs.

## Final editorial acceptance active

Input pass-002, two explained unknowns. No classification changes authorized in this check.

## Terminal handoff · round 2 · incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

The percentage rounds up. File $50C3 (bank 2, CPU $D0B3) and $6B4D (bank 3, CPU $EB3D) remain unknown in low view [0,1,2,3]. [Rejection review](redirect/r2/review.md) accepted above. All seven [leads](leads.json) verified in pass-002. No productive open method or blocking dependency. Preserve both unknowns unless new structural evidence discriminates code from data.

Final [checkpoint](pass-002-verification.json), [map](../maps/current.json) and internal state agree with frozen commentary inputs. Configured binary store and map validation succeeded. [Editorial audit](../commentary/audit.json) covers 143 regions and 819 units. [Verification](../commentary/verification.json) matches final source and unchanged input, byte-identical. Checked all review locations and refreshed [reading copy](../commentary/reading-after.asm) against source. [Coverage and decisions](../commentary/progress.md), [uncertainties](../commentary/uncertainties.md), [scenario limits](scenarios.json). One nonblocking missing feature [NES-01](toolkit-issues.md). No new execution claims.

[Archive options](../archive-options.json) preserve both redirect plans and reviews and the prior commentary handoff and uncertainties. Only the superseded instruction copies are listed for omission. Verified all 18 Markdown paths against the selection rules and checked the game profile against [release research](gameplay.md). No archive, publication or cleanup performed. Disk 23G free, scratch 1.1M.

## Round 3 · Pass 003 disassembly handoff

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Independently counted the physical complement of pass-002 in analysis/state.json and maps/current.json. Both matched exactly `[[20675,1],[27469,1]]` (offset, length), two bytes within the ten-byte limit. The explicit user batch exception authorizes generic Data of unknown meaning only for these bytes. Applied map.annotate with Manual provenance and 0.5 confidence to reflect unresolved alternatives. In low view [0,1,2,3], file $50C3–$50C3 (bank 2, CPU $D0B3) follows a converged return and $6B4D–$6B4D (bank 3, CPU $EB3D) follows an unconditional loop jump. Either could still be an RTS, including a redundant exit or empty handler. [Prior review](redirect/r2/review.md) stands. No new research, execution, reachability claims or lead changes.

All 141 prior regions preserved. 143 regions total, 28512 Code, 37040 Data including 16 header bytes, 65536 Image. PRG banks 0–7 respectively (Code/Data) 6497/1695, 4463/3729, 6456/1736, 6860/1332, 1925/6267, 1262/6930, 1049/7143, 0/8192. CHR banks 0–7 each 8192 Image. Zero unknown in every bank.

Validated before and after annotation. Saved state, exported current map and [pass-003 map](../maps/pass-003.json) agree exactly. [Fresh checkpoint](pass-003-verification.json) byte-identical to unchanged input. Next phase should refresh commentary from pass-003 and retain both uncertainties. [NES-01](toolkit-issues.md) unchanged, nonblocking. Disk 23G free and scratch 1.1M before and after.

## Round 3 · Commentary active

Input pass-003, no lead IDs consumed or produced. Reconcile prior review and both Manual records.

## Round 3 · Redirect closure active

[Commentary handoff](../commentary/progress.md) verified pass-003, 143 reviewed regions and 819 units. Both single-byte Manual regions have individual explanations and source locations. No leads consumed or produced. Close the ledger against the existing review under the user exception.

## Round 3 · Final editorial acceptance active

Input pass-003 after redirect closure. Verify current review, naming, readable source and exact rebuild.

## Terminal handoff · round 3 · mapped under the user exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Pass-003 entered and left commentary, redirect and final acceptance unchanged. Of the total, 131,086 bytes retain structural evidence. The [two Manual Data exceptions](final-conclusions.md) at decimal [[20675,1],[27469,1]] remain possible RTS instructions. This handoff supersedes the round 2 coverage figure only under the explicit user authorization. No new execution claims. See [scenarios](scenarios.json) for natural and artificial visits.

[Redirect closure](redirect/r3/handoff.md) retained all seven verified [leads](leads.json), none ready, consumed or produced. [Checkpoint](pass-003-verification.json) and [current map](../maps/current.json) agree with saved state and both frozen commentary inputs. Store and portable map validation passed. The [strict audit](../commentary/audit.json) accepted all 143 regions and 819 units. The [final rebuild](../commentary/verification.json) matched the original ROM byte for byte. Source digest and refreshed [reading copy](../commentary/reading-after.asm) independently checked. [Editorial decisions](../commentary/progress.md) and [uncertainties](../commentary/uncertainties.md) retained.

Checked [archive options](../archive-options.json) against scripts/archive.py. All 25 Markdown paths accounted for, including ten additional selections and six superseded instruction copies omitted. Game profile checked against [release and manual evidence](gameplay.md). One [missing feature NES-01](toolkit-issues.md), no blockers. Disk 23G free, scratch 1.1M. Ready for archive. No archive, publication or cleanup performed.
