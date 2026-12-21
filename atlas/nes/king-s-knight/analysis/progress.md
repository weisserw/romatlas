# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Initialized input 5d9e4311…6231. No previous checkpoint or leads. Baseline pending.

## Disassembly pass 1 handoff
ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Bank | Code | Data including Image/Text | Unknown | Observed code bytes
---|---|---|---|---
Header | 0 | 16 | 0 | 0
PRG0 | 7271 | 921 | 0 | 2527
PRG1 | 6029 | 2163 | 0 | 1937
PRG2 | 0 | 8192 | 0 | 0
PRG3 | 0 | 8192 | 0 | 0
CHR0 | 0 | 8192 | 0 | 0
CHR1 | 0 | 8192 | 0 | 0
CHR2 | 0 | 8192 | 0 | 0
CHR3 | 0 | 8192 | 0 | 0
All | 13300 | 52252 | 0 | 4464

Structural classification complete. All 400 regions have evidence. Commentary and editorial gates open. No incoming leads. [Baseline](baseline-verification.json), [initial](pass-001-verification.json) and [refined](pass-001b-verification.json) verified byte identical to workspace SHA. map.validate ok, [current](../maps/current.json) matches [checkpoint](../maps/pass-001b.json), [source](../generated/pass-001b/game.asm). Refined table boundary at $CBE3 after ten $CBCF entries and split $8FB8 parameters. No change in totals. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Fixed CNROM [0,1,2,3], CPU minus $7FF0 for PRG file offsets. [Graph](graph1.py) plus $ADDE and [inspection](inspect1.py) led to 6414 instruction starts. $BE79 BIT consumes alternate $BE7A LDX #0 from $BEB0, share both bytes once. No other overlap. $ADDE..ADEA copies the coordinate writeback prefix at $ADC4 through both indexed stores and returns instead of tail drawing, valid with $4F slot and $42/$44 coordinates, actual caller unknown. $8CC9..CB low confidence generic constants between title jump and ending, descending small values with implausible BMI/BRK alternative.

Vectors $BEB3/$8E52/$BF36 enter NMI save/controller/restore, reset PPU/RAM init and IRQ save/restore. Static flow plus six indirect jumps. $8130 indexes low/high arrays by stage 0..9 including $8C36 underground variant. $8FA5 indexes eight shot responses after masking low three bits. $9C7B/$9C91 use one-based split arrays after tile upper field filtering, 1..14 and 23..27 reduced by eight for the latter. $A2FC indexes split slot handlers after increment, $A425 uses type translation into 11 drawing routines. Both push artificial return addresses to resume loop bookkeeping at $A2FF and $A428. Handler bodies, shared fields, stack returns and adjoining data boundaries support structure independent of selector reachability. [Classification](classify1.py) documents roles, not a resume script. Gaps reviewed against indexed references, adjacent control flow and repeated layouts. Audio pointers/streams through $CB4E, stage pointers from $CB4F and repeated map and tile patterns through $FF5A, zero tail and vectors. Apparent isolated JSR/JMP triples in repeated high PRG patterns lack supporting flow. Individual stream and small table meanings remain provisional. CHR is separate PPU storage.

[Scenarios](scenarios.json) and [gameplay](gameplay.md) record routes, gains and terminal screens. [Retained frames and snapshots](pass1/). Emulator steps capped at 50M operations/150s per segment. Initial all-event 120-frame trace hit 30s timeout and was discarded. Four-frame exploratory A+Left trace after fight superseded by isolated three-frame Instruction windows, detail capacity zero drops all detail intentionally, aggregate drops zero. 2187 unique accepted starts across selected windows, all within graph. Natural knight play, then separately patched progress, boss and terminal outcomes. No unsupported execution extrapolation. $8BE0 uses completion/timer/Y, $88DE stores results, $8964 assembles survivors and $B179 initializes a stage. $8370 allocates boss slots and $8C20 tests victory. Postboss setup alone showed formation, no proven defeat. Further ordinary play did not extend structural paths. Next review all source names, routine and variable commentary including overlapping entry. No residual intervals.

## Round 1 — commentary active

[Disassembly handoff](round1.md) accepted at pass-001b. No lead IDs consumed or produced. Review all classified source.

## Round 1 — redirect active

[Commentary](commentary1.md) reviewed all 400 regions, byte-identical pass-001b source with refreshed reading copy. No structural leads consumed or produced. Final acceptance awaits redirect.

## Round 1 — redirect complete

[Review](redirect/r1-review/review.md) on pass-001b confirmed empty unknown complement and unchanged totals. Checked target domain against ten event streams, alternate entries and shot alias. No new runtime inputs, proposals, accepted bytes or [ready leads](leads.json). [Commentary verification](../commentary/verification.json) retained. Final editorial audit and verification pending. [No toolkit issues found](toolkit-issues.md).

## Round 1 — terminal handoff, whole-ROM complete

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

[Disassembly](round1.md) → [commentary](commentary1.md) → [redirect r1-review](redirect/r1-review/review.md) → [final editorial acceptance](../commentary/editorial-audit.md). Input and output for final acceptance both [pass-001b](pass-001b-verification.json). No lead IDs consumed, produced or pending in [leads](leads.json). No structural revisions. Both store and portable map validation returned ok. Current state, current map and frozen copies match checkpoint SHA-256 4f63e51f3d720011558b2d9c35ac27a038cda284ae644c5a9460062573834c80.

[Audit](../commentary/audit.json) passed for all 400 regions and 554 contiguous reviewed unit slices. [Verification](../commentary/verification.json) confirms byte identity with input 5d9e43118d31603e1e8b143365c185bc470b2c712c88d9340a1f0075d33f6231. [Reading copy](../commentary/reading-after.asm) matches [current source](../commentary/source/game.asm). Execution evidence covers 4,464 of 13,300 code bytes including artificial [scenarios](scenarios.json). Late screens used RAM shortcuts. Natural victory and [remaining interpretations](../commentary/uncertainties.md) are unverified. [No toolkit issues found](toolkit-issues.md).

[Archive options](../archive-options.json) retain all three additional handoffs. No disposable Markdown identified. Archive and publication have not run. Disk check at handoff showed 23 GiB available and 69 MiB of scratch retained.
