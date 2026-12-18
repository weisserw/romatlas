# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 — pass-001, incomplete

ROM classification: 99.97% (131045 / 131088 bytes classified; 43 bytes unknown).

Code 45374, other structural data including header 85671. All 991 regions carry evidence, 73 labels. Source commentary and editorial review pending. Observed spans total 12567 bytes. [Scenario windows](scenarios.json) cover 6,009 unique physical accepted instruction starts (2,406 natural and 4,479 artificial, with overlap). Timing and branching leave static-only regions, and a few overlapping alternate entries use canonical BIT instruction spans in the map.

| Physical bank | Code | Data | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| 0 | 1419 | 6773 | 0 |
| 1 | 2479 | 5708 | 5 |
| 2 | 7533 | 659 | 0 |
| 3 | 7027 | 1158 | 7 |
| 4 | 0 | 8192 | 0 |
| 5 | 7 | 8185 | 0 |
| 6 | 3055 | 5133 | 4 |
| 7 | 3307 | 4884 | 1 |
| 8 | 851 | 7340 | 1 |
| 9 | 7 | 8185 | 0 |
| 10 | 0 | 8192 | 0 |
| 11 | 7 | 8185 | 0 |
| 12 | 4707 | 3481 | 4 |
| 13 | 7 | 8185 | 0 |
| 14 | 7160 | 1029 | 3 |
| 15 | 7808 | 366 | 18 |

Unknown file offsets with decimal lengths: $026A1+5, $06050+1, $06062+2, $06145+3, $06A3F+1, $0D0A1+1, $0D38C+1, $0D8B7+1, $0DB10+1, $0F4DD+1, $10A12+1, $18B1D+3, $19808+1, $1D45D+3, $1E2FD+6, $1E5BC+1, $1E5E7+2, $1F01C+1, $1F231+4, $1F240+1, $1F61E+1, $1F83B+1, $1F8C2+1.

No incoming leads. [Vector discovery](vector1.json) used reset, NMI and IRQ in [0,1,14,15], 12,000 budget static-only, 73 candidates. Reset $FFF3 resets MMC1 via $FFF2. $D81D establishes stack and mapper, $F938 serializes $07B1 into $E000. Lower PRG pages map as 2p,2p+1 with upper 14,15. Fixed-only static views leave unnecessary lower slots unresolved. Replicated high reset views describe the mirrored stub, not post-write reachability. [Control ledger](predecessors1.json) records chosen incoming physical predecessor or explicit contract per start, with sampled roots in r1*.json. See [static traversal](static1.py), [additional contracts](contracts1.py) and [data boundaries](map1.py). Fixed-bank lower window values in the ledger are traversal hints, not blanket promises across calls. Special cases include page-6 designer NMI, duplicate page-0/6 mapper shims and page-1 return from $E49A. BIT overlapping immediate loads or INX implement short skips. A known A=2 at $AF50 prevents falling through into data.

Bank 0 intro dispatch indexes split arrays at $949A and $94A6. The channel engine calls via $AD43, and its record and sequence readers anchor the following sound data. Bank 1 handles play and score paths. Page 3 $9073 reads split descriptor lists at $9A04 and $9A19, then jumps through the selected word. Shared mode, player, course and exit handlers agree with the indexed lists. Page 6 designer dispatch via $93B8 and layout tables precede patterned course fields. PPU transfers through $F231 anchor graphic blocks in pages 2 and 5. Broader Data spans combine repeating masks, lookup arrays, tile text and packed fields. Adjacent instructions, operand references, byte-pattern runs and scans for control sequences checked before assignment. Generic bounds do not assert a single schema. Recheck large mixed payloads in commentary if code signatures emerge, especially the page-4 and page-5 tails.

[Natural menu and editor, patched practice, hole 18 and results](gameplay.md) are documented in the scenario checklist. A preliminary 180-frame fully traced startup hit 90 s and was discarded. Short windows then completed without aggregate drops. Detail capacity zero intentionally dropped event detail. Edited routes used clean pre-branch saves and fresh button arrays on restore. Further golf repetition offered little prospect for isolated return bytes. Results after the final-hole experiment remained on screen through Start/A. No natural completion or exhaustive mode coverage claimed.

Redirect should check $026A1 against the nearby standalone audio vectors (self-loop and two RTS), $06062 for branch-entry constraints, $18B1D for a trap after editor RTI, $1E2FD for short pointer/data relationships, $1F231 for the $0316 getter contract, and $1D45D for a duplicate zero-return tail. Remaining bytes mostly isolated $60s or adjacent runs. Their immediate neighbours alone did not resolve function, padding or table boundaries. Use exact consumer and endpoint evidence. Reconsider the small clustered field block $0D0A2 and $1E5E7/$1E5E9 sequence against any better evidence.

[Verified baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both byte-identical, SHA-256 54295bd0a655393e294956cfcbf477b35af51bdfa92ebbee75fe93b4630be79b. map.validate and map.save successful, [internal store](state.json), [current export](../maps/current.json), [frozen map](../maps/pass-001.json), [ca65 source](../generated/pass-001/game.asm). Checkpoint map SHA-256 03e7781ef61d204a42ad9db2c2496d50e5883e5fcd668a3c97acba7c36f4216b. [Toolkit report](toolkit-issues.md) has one missing-feature finding for NES input shape and silent ignored requests. Workaround verified, no blocker. Disk at handoff 24 GiB free, scratch 4.2 MiB. Scratch D is a disposable decode cache rebuilt with mkcache.py. Do not rerun SAVE over a populated map.

## Round 1 commentary evidence

[LocatePatternPixel](../commentary/uncertainties.md) identifies a twenty-entry split pointer consumer. Physical $1E5E8 is currently unresolved next to $1E5E7, despite all twenty decoded addresses matching the same tile-band stride. Redirect should independently check the exact split and scope. [Source review and verification](../commentary/progress.md) completed without map edits.

## Round 1 — redirect handoff for pass-001

[Plan](redirect/r1-contracts/plan.md), [findings and verification](redirect/r1-contracts/findings.md), [exact complement](redirect/r1-contracts/ledger.txt), [leads](leads.json). Eight Static proposals total 23 bytes. First review row-high and screen-noop, then audio-spin, designer-spin, wind-branch, grid-zero, position-y and scroll-gap. No bytes accepted in redirect. If all accepted, 20 isolated or clustered $60 bytes remain, listed in findings. The new split return has a mode selector and stack contract, absent for the other return candidates. No productive graph deferred. Return to disassembly for independent review. Current checkpoint unchanged at 131045 classified, 43 unknown. Artificial results extended through scorecard and menu, 82 additional distinct accepted physical starts, no unknown fetch. [Replay and captures](scenarios.json). No new toolkit issues, [NES-01](toolkit-issues.md) missing input documentation/validation has a working workaround. Disk 24 GiB free, scratch 4.2 MiB.

## Round 2 — pass-002, incomplete

ROM classification: 99.98% (131068 / 131088 bytes classified; 20 bytes unknown).

45390 code, 85678 data including header. All 999 regions annotated with evidence, 80 labels. Verified all eight r1-contracts leads as Static after [independent ROM, decode and context checks](pass2.py) and review of [source contracts](redirect/r1-contracts/findings.md). 16 new code bytes and 7 data. No reachability upgrade. All 991 prior entries preserved.

| Physical bank | Code | Data | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| 0 | 1419 | 6773 | 0 |
| 1 | 2482 | 5708 | 2 |
| 2 | 7533 | 659 | 0 |
| 3 | 7029 | 1158 | 5 |
| 4 | 0 | 8192 | 0 |
| 5 | 7 | 8185 | 0 |
| 6 | 3056 | 5133 | 3 |
| 7 | 3307 | 4884 | 1 |
| 8 | 851 | 7340 | 1 |
| 9 | 7 | 8185 | 0 |
| 10 | 0 | 8192 | 0 |
| 11 | 7 | 8185 | 0 |
| 12 | 4710 | 3481 | 1 |
| 13 | 7 | 8185 | 0 |
| 14 | 7163 | 1029 | 0 |
| 15 | 7812 | 373 | 7 |

* row-high at file $1E5E8 +1 verified. First high byte of 20 split row addresses. $E4BF clamps (row minus 16) at zero and shifts right three below $B0. $E5D8,Y and $E5EC,Y yield $6000 + 352*Y through Y=19.
* screen-noop at file $0D0A1 +1 verified. Mode 2 is stored at file $0741A and $1D926. Page 3 split loads $9092,X and $9097,X at the fixed dispatcher select this RTS. Stacked $F111 resumes $F112.
* audio-spin at file $026A1 +3 verified. Following the unconditional audio loop, JMP encodes its own bank-local PC exactly as at $95DF and designer $8B0D. No fallthrough to the two unresolved bytes before voice pointers.
* designer-spin at file $18B1D +3 verified. Between designer RTI and pad sampling, JMP encodes its own page-local PC like the independent $95DF and $A691 loops. No entry or purpose inferred.
* wind-branch at file $06062 +2 verified. BEQ skips exactly the complete random wind and display path at $A054 to the next option handler at $A0AA. Both return on the same stack. Incoming Z unknown.
* grid-zero at file $1D45D +3 verified. Complete A=0, Z set exit matching both directional grid cutoffs at $D43F and $D44A. Paired independent exits at file $056DD and $056E0 corroborate this idiom. No third caller inferred.
* position-y at file $1F231 +4 verified. LDA $0316 and RTS return the high Y byte. Player one starts at $0300, offset $16 copied to PositionCopy+3 and restored to BallY, also high subtraction operand.
* scroll-gap at file $1E2FD +6 verified. Two 00-prefixed triples between scroll RTS and pad gate load. BRK resumes into streams crossing the load, IRQ has no inline parser. No compatible transfer or coherent pointer list. Format unresolved.

Remaining physical offsets with lengths are $026A4+2, $06050+1, $06145+3, $06A3F+1, $0D38C+1, $0D8B7+1, $0DB10+1, $0F4DD+1, $10A12+1, $19808+1, $1E5BC+1, $1E5E7+1, $1F01C+1, $1F240+1, $1F61E+1, $1F83B+1, $1F8C2+1.

Every remaining byte is $60. Checked adjacent raw sequences and accepted return sites against the [prior ledger](redirect/r1-contracts/ledger.txt). There are 25 established RTS starts after another RTS or absolute JMP, including the intro split handler at $014A9. These show a return is plausible, yet ordinary exits have independent branches, table selection or fetches. The $06145 cluster lies between a loop exit and the $A138 target called at $1D9BB. Both a series of short stubs and a repeated separator fit. The $026A4 pair lies outside the voice lists. No known record extent covers these bytes, nor does exact PC matching for a self-loop imply adjacent returns. Reopen for an independent stack contract, record bound or discriminating convention. Arbitrary calls would merely test RTS. No unchanged lead retries needed.

Reused [broad gameplay](gameplay.md) and [scenario evidence](scenarios.json) through natural menus and editor, artificial practice, hole 18, results, scorecard and menu return. No further identifiable terminal route or targeted input exposing these gaps. No new runs. 6091 distinct physical starts across windows (2406 natural and 4753 artificial with overlap), 12567 bytes marked Observed in the map.

Internal validation and save, export and [pass-002 checkpoint verification](pass-002-verification.json) succeeded. [Map](../maps/pass-002.json) c5406ed33cf2b0a13589a1deabac69bda9ff3789f401e8302757969c2acc5ea3. [Generated assembly](../generated/pass-002/game.asm) rebuilt SHA-256 54295bd0a655393e294956cfcbf477b35af51bdfa92ebbee75fe93b4630be79b byte-identically. [NES-01](toolkit-issues.md) missing input documentation and validation remains worked around, no blocker or new issue. 24 GiB free, scratch 4.2 MiB. Commentary pending for current checkpoint. Reconcile RowBaseHigh with existing alias and revisit AudioTestData voice list description. Prior commentary untouched.
