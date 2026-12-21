# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly — incomplete

ROM classification: 54.52% (428810 / 786448 bytes classified; 357638 bytes unknown).

[Per-bank counts](d1/counts.md) and [half-open unknown file ranges in hex](d1/unknown.tsv). 17,226 code including 16,548 bytes observed across 7,750 distinct physical starts, 678 static. 411,584 data. All 1,210 classified regions have evidence. Editorial work pending. No inherited lead IDs or attempted redirect leads.

* [Baseline](baseline-verification.json) rebuilt identically. Discard pass-001 for analysis purposes, it captured the empty pre-export map. After map.validate, save and export, [pass-001b](pass-001b-verification.json) verified byte-identical b0d74f4270ad5855f10224c460956f6dfe41d6673a38262ad0d37aa9ce103dd5. State, current and pass-001b map matched SHA256 e2a5dcab1a1af383ed8f5841f794de2f33111ea92030ccca44757eeb6530a673.
* [Scenarios](scenarios.json), [controls and trace recipe](gameplay.md). MMC3 initial [0,1,62,63]. Reset $FFF0 selects mode zero and jumps $C000. NMI $C341 saves registers and services PPU. IRQ $0029 executes in RAM. Static vector discovery d1/disc.py stopped at stores within 9 instructions. d1/obs.txt and arms.txt show observed and static paths. All 29 windows deliberately dropped detail, no aggregate overflow. d1/classify.py checks physical alignment, branches with a same-slot return or join and no intervening call or mapper change. Three overlapping alternate entries at physical $7F03C, $7F062, $7F63E use a BIT operand as PHA or CLC. Keep covering BIT and document these in commentary.
* [Room shortcut](d1/catch.py) and [results](scenarios.json). From natural first door transition, patch $03 at bank 19 $A115 before the loader assigns $055E/F. Late patch $055E mixed graphics for $0D. Early $0E plus action inputs confirmed Dedede with enemy bar, $9A monochrome late level, $11 star scene and $13 fountain without credits after extra 240 frames. These are artificial. Additional similar rooms mainly reused loaders. Redirect should identify the script or event prerequisite before pursuing credits, which direct room edits did not trigger.
* High confidence static header, CHR as PPU backing only, vectors and PRG 0–17 data. d1/rooms.py checks all 327 distinct bank 18 triplets at $84D1/$875F/$88A6 (adjacent $147 lengths and high-page access, $E648 consumer) with $C43A literal, repeated, increment and back-reference commands through exact FF ends. d1/more.py fits additional packed streams in gaps. The parallel secondary arrays $8A80/$8BC7/$8D0E resolve 327 unique starts with both counted sections fitting via $E684. Payloads between remain undifferentiated data. Palette-like values, quantized pages and bank 17 bit patterns judged non-code after checking adjacent streams and context conflicts, without assuming exact purpose. No natural access implied for untested records.
* For redirect investigate $A0C2 in bank 19 reading room exits via bank 18 $8F82/$90CB. Resolve split table extent and 5-byte records independently of sampled selectors. Trace interpreted commands in mixed code banks before treating address arrays as code. See [toolkit issues](toolkit-issues.md), one nonblocking missing feature NES-01, no confirmed or suspected bugs.

Round 1 redirect pass-001b. [Plan and revised inferences](redirect/r1/plan.md), [outcomes and deferrals](redirect/r1/handoff.md), [ledger](redirect/r1/ledgerfinal.tsv). Six ready proposals in leads.json. Correction to script fallthroughs from node deletion and independent sequence trace. No map edits.

## Round 2 disassembly complete, classification incomplete

ROM classification: 74.25% (583905 / 786448 bytes classified; 202543 bytes unknown).

Input pass-001b. [Verified pass-002](pass-002-verification.json), [bank counts](d2/counts.md), [unknown ranges](d2/unknown.tsv), [lead outcomes](leads.json) and [evidence and next tests](d2/handoff.md). R1-room, R1-credits, R1-vm, R1-flow, R1-audio and R1-frame verified within documented limits. Added 155095 bytes including 11554 observed and 15279 static code. [Trace gains](d2/audit) include artificial ending and four [ordinary routes](scenarios.json). No toolkit issues found this pass. [Report](toolkit-issues.md) retains nonblocking NES-01. Commentary review pending for current source.

## Round 3 disassembly complete, classification incomplete

ROM classification: 92.88% (730451 / 786448 bytes classified; 55997 bytes unknown).

Input pass-002. [Verified pass-003](pass-003-verification.json), [bank counts](d3/counts.md), [unknown ranges](d3/unknown.tsv), [lead outcomes](leads.json) and [evidence and next tests](d3/handoff.md). R2-vm, R2-native, R2-contracts, R2-data verified with corrections. Added 146546 bytes net and corrected eight earlier default-command bytes to native code. 107717 code including 29329 observed, 622734 data. Evidence on all 4702 regions. [Ordinary routes](scenarios.json) add 1227 observed instruction bytes. No toolkit issues found this pass. [Report](toolkit-issues.md) retains nonblocking NES-01. Current-source commentary pending.

## Round 4 disassembly complete, classification incomplete

ROM classification: 100.00% (786438 / 786448 bytes classified; 10 bytes unknown).

Input pass-003. [Verified pass-004](pass-004-verification.json), [bank counts](d4/counts.md), [unknown ranges](d4/unknown.tsv), [lead outcomes](leads.json) and [evidence and next tests](d4/handoff.md). R3-native, R3-inline, R3-indexed, R3-data and R3-vm verified with corrections at 50915, 50BCA, 5A198 and 7222C. Added 55987 static bytes net, including 31826. 120771 code including 29329 observed, 665667 data. Evidence on all 6220 regions. [Ordinary routes](scenarios.json) add zero observed bytes. No toolkit issues found this pass. [Report](toolkit-issues.md) retains nonblocking NES-01. Current-source commentary pending.

## Round 5 disassembly complete, classification incomplete

ROM classification: 100.00% (786443 / 786448 bytes classified; 5 bytes unknown).

Input pass-004. [Verified pass-005](pass-005-verification.json), [per-bank counts](d5/counts.md), [remaining ranges](d5/unknown.tsv), [lead history](leads.json), [evidence and limits](d5/handoff.md). R4-action, R4-vector and R4-audio verified as Static generic data by relocated operands, vector boundary and duplicated restore fragment respectively. 120771 code including 29329 observed, 665672 data. Evidence on all 6223 regions. Five isolated possible returns remain. Reused [scenario evidence](scenarios.json) including artificial ending, no new execution. No new toolkit issues found. [NES-01](toolkit-issues.md) remains a nonblocking missing feature. Current-source commentary pending.

## Terminal review

[Pass-005 handoff](terminal-handoff.md) and [R5 rejection review](redirect/r5/handoff.md) supersede earlier open queues. Five unknown bytes remain. No further evidenced classification proposal emerged.

## Round 6

[Pass-006](d6/handoff.md) records the five user-authorized manual exceptions, unchanged prior evidence, verification and [bank totals](d6/counts.md). No lead status changed. The pass-005 ambiguity remains.
