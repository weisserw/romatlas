# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly in progress

Initialized workspace, no input checkpoint or leads. Baseline pending.

## Round 1 disassembly — incomplete

ROM classification: 54.52% (428810 / 786448 bytes classified; 357638 bytes unknown).

[Per-bank counts](d1/counts.md) and [half-open unknown file ranges in hex](d1/unknown.tsv). 17,226 code including 16,548 bytes observed across 7,750 distinct physical starts, 678 static. 411,584 data. All 1,210 classified regions have evidence. Editorial work pending. No inherited lead IDs or attempted redirect leads.

* [Baseline](baseline-verification.json) rebuilt identically. Discard pass-001 for analysis purposes, it captured the empty pre-export map. After map.validate, save and export, [pass-001b](pass-001b-verification.json) verified byte-identical b0d74f4270ad5855f10224c460956f6dfe41d6673a38262ad0d37aa9ce103dd5. State, current and pass-001b map matched SHA256 e2a5dcab1a1af383ed8f5841f794de2f33111ea92030ccca44757eeb6530a673.
* [Scenarios](scenarios.json), [controls and trace recipe](gameplay.md). MMC3 initial [0,1,62,63]. Reset $FFF0 selects mode zero and jumps $C000. NMI $C341 saves registers and services PPU. IRQ $0029 executes in RAM. Static vector discovery d1/disc.py stopped at stores within 9 instructions. d1/obs.txt and arms.txt show observed and static paths. All 29 windows deliberately dropped detail, no aggregate overflow. d1/classify.py checks physical alignment, branches with a same-slot return or join and no intervening call or mapper change. Three overlapping alternate entries at physical $7F03C, $7F062, $7F63E use a BIT operand as PHA or CLC. Keep covering BIT and document these in commentary.
* [Room shortcut](d1/catch.py) and [results](scenarios.json). From natural first door transition, patch $03 at bank 19 $A115 before the loader assigns $055E/F. Late patch $055E mixed graphics for $0D. Early $0E plus action inputs confirmed Dedede with enemy bar, $9A monochrome late level, $11 star scene and $13 fountain without credits after extra 240 frames. These are artificial. Additional similar rooms mainly reused loaders. Redirect should identify the script or event prerequisite before pursuing credits, which direct room edits did not trigger.
* High confidence static header, CHR as PPU backing only, vectors and PRG 0–17 data. d1/rooms.py checks all 327 distinct bank 18 triplets at $84D1/$875F/$88A6 (adjacent $147 lengths and high-page access, $E648 consumer) with $C43A literal, repeated, increment and back-reference commands through exact FF ends. d1/more.py fits additional packed streams in gaps. The parallel secondary arrays $8A80/$8BC7/$8D0E resolve 327 unique starts with both counted sections fitting via $E684. Payloads between remain undifferentiated data. Palette-like values, quantized pages and bank 17 bit patterns judged non-code after checking adjacent streams and context conflicts, without assuming exact purpose. No natural access implied for untested records.
* For redirect investigate $A0C2 in bank 19 reading room exits via bank 18 $8F82/$90CB. Resolve split table extent and 5-byte records independently of sampled selectors. Trace interpreted commands in mixed code banks before treating address arrays as code. See [toolkit issues](toolkit-issues.md), one nonblocking missing feature NES-01, no confirmed or suspected bugs.

## Round 1 — commentary in progress

Input pass-001b verified. No lead IDs. Classification percentage reported.

## Round 1 — commentary complete for pass-001b

All classified ranges reviewed. ROM classification remains 54.52%. [Commentary progress](../commentary/progress.md), [fresh verification](../commentary/verification-round1.json) and refreshed local reading-after.asm. [Redirect questions](../commentary/uncertainties.md) include independent exit list consumers and a possible 49-entry tileset index. No prior lead IDs. No new toolkit issues. Final editorial audit pending.

## Round 1 — redirect in progress

Input pass-001b, commentary verification-round1, no inherited lead IDs.

## Round 1 redirect complete

pass-001b, commentary verification-round1, no inherited IDs. ROM classification unchanged 54.52% (428810 / 786448, 357638 unknown). [Handoff](redirect/r1/handoff.md), [full disposition ledger](redirect/r1/ledgerfinal.tsv), [method changes](redirect/r1/plan.md), [ready leads](leads.json) R1-room, R1-credits, R1-vm, R1-flow, R1-audio, R1-frame. Whole population checks, mapper-aware continuations, script conflict review and artificial credits through THE END. Review together in disassembly including seq.json before applying static walks. No toolkit issues found this pass. [Report](toolkit-issues.md) retains one nonblocking missing feature NES-01, no bugs.

## Round 2 — disassembly in progress

Input pass-001b with six R1 leads listed above. Preserve commentary for reuse.

## Round 2 disassembly complete, classification incomplete

ROM classification: 74.25% (583905 / 786448 bytes classified; 202543 bytes unknown).

Input pass-001b. [Verified pass-002](pass-002-verification.json), [bank counts](d2/counts.md), [unknown ranges](d2/unknown.tsv), [lead outcomes](leads.json) and [evidence and next tests](d2/handoff.md). R1-room, R1-credits, R1-vm, R1-flow, R1-audio and R1-frame verified within documented limits. Added 155095 bytes including 11554 observed and 15279 static code. [Trace gains](d2/audit) include artificial ending and four [ordinary routes](scenarios.json). No toolkit issues found this pass. [Report](toolkit-issues.md) retains nonblocking NES-01. Commentary review pending for current source.

## Round 2 — commentary in progress

Input pass-002 verified, percentage reported. R1 leads consumed in disassembly.

## Round 2 — commentary complete, redirect in progress

pass-002 unchanged. All 3167 classified regions reviewed, 766 unknown intervals. [Verification](../commentary/verification-round2.json) byte-identical with refreshed reading copy. [Scope](../commentary/progress.md) and [open questions](../commentary/uncertainties.md). No new leads during commentary. Redirect starts from these findings and d2/handoff.md.

## Round 2 redirect complete

pass-002 and verification-round2. ROM classification unchanged at 74.25% (583905 / 786448, 202543 unknown). [Plan](redirect/r2/plan.md), [handoff](redirect/r2/handoff.md), [ledger](redirect/r2/ledger.tsv), [proposals](redirect/r2/intervals) and [leads](leads.json). R2-vm, R2-native, R2-contracts, R2-data ready. Static conditional bank propagation, nested argument checks, stack dispatch analysis, local routine contracts and repeated data inspection propose 142784 bytes, none accepted here. 59759 outside this proposal. No new execution. No toolkit issues found this pass. [Report](toolkit-issues.md) retains nonblocking NES-01.

## Round 3 — disassembly in progress

Input pass-002, four R2 leads above.

## Round 3 disassembly complete, classification incomplete

ROM classification: 92.88% (730451 / 786448 bytes classified; 55997 bytes unknown).

Input pass-002. [Verified pass-003](pass-003-verification.json), [bank counts](d3/counts.md), [unknown ranges](d3/unknown.tsv), [lead outcomes](leads.json) and [evidence and next tests](d3/handoff.md). R2-vm, R2-native, R2-contracts, R2-data verified with corrections. Added 146546 bytes net and corrected eight earlier default-command bytes to native code. 107717 code including 29329 observed, 622734 data. Evidence on all 4702 regions. [Ordinary routes](scenarios.json) add 1227 observed instruction bytes. No toolkit issues found this pass. [Report](toolkit-issues.md) retains nonblocking NES-01. Current-source commentary pending.

## Round 3 — commentary in progress

Input pass-003 verified, percentage reported. No outstanding ready R2 leads.

## Round 3 — commentary complete, redirect in progress

Input and output pass-003. [Scope](../commentary/progress.md) covers classified regions. [Verification](../commentary/verification-round3.json) byte-identical with refreshed reading copy. No new IDs during commentary. Redirect starts with [questions](../commentary/uncertainties.md) and d3/handoff.md.

## Round 3 redirect complete

[Input and output pass-003](pass-003-verification.json), 730451 classified and 55997 unknown. [R3 handoff](redirect/r3/handoff.md), [exact ledger](redirect/r3/ledger.tsv) and [intervals](redirect/r3/intervals) propose 55983 static bytes for independent review with 14 outside proposals. Added R3-native, R3-inline, R3-vm, R3-indexed, R3-data in [leads](leads.json). Check IDs 3644 and 3648 and embedded callbacks. No new toolkit issues found. [NES-01](toolkit-issues.md) remains one nonblocking missing feature.

## Round 4 — disassembly in progress

Input pass-003, five R3 leads above.

## Round 4 disassembly complete, classification incomplete

ROM classification: 100.00% (786438 / 786448 bytes classified; 10 bytes unknown).

Input pass-003. [Verified pass-004](pass-004-verification.json), [bank counts](d4/counts.md), [unknown ranges](d4/unknown.tsv), [lead outcomes](leads.json) and [evidence and next tests](d4/handoff.md). R3-native, R3-inline, R3-indexed, R3-data and R3-vm verified with corrections at 50915, 50BCA, 5A198 and 7222C. Added 55987 static bytes net, including 31826. 120771 code including 29329 observed, 665667 data. Evidence on all 6220 regions. [Ordinary routes](scenarios.json) add zero observed bytes. No toolkit issues found this pass. [Report](toolkit-issues.md) retains nonblocking NES-01. Current-source commentary pending.

## Round 4 — commentary in progress

Input pass-004 verified, percentage and residuals reported. All five R3 leads consumed.

## Round 4 — commentary complete, redirect in progress

Input and output pass-004. [Scope](../commentary/progress.md) covers classified regions. [Verification](../commentary/verification-round4.json) byte-identical with refreshed reading copy. No new IDs during commentary. Redirect starts with [questions](../commentary/uncertainties.md) and d4/handoff.md.

R4 started from pass-004 with [alternate template and split operand plan](redirect/r4/plan.md).

## Round 4 redirect complete

Pass-004 unchanged, 786438 classified and 10 unknown. [R4 evidence and residuals](redirect/r4/handoff.md) compare relocated action copies, audio restore frames, split addresses, transfer families and vector overlap. Added R4-action, R4-vector and R4-audio ready for independent review, five proposed Static generic data bytes, none accepted here. Five single-byte alternatives unresolved. No new toolkit issues found. [NES-01](toolkit-issues.md) nonblocking.

## Round 5 — disassembly in progress

Input pass-004 and three R4 leads.

## Round 5 disassembly complete, classification incomplete

ROM classification: 100.00% (786443 / 786448 bytes classified; 5 bytes unknown).

Input pass-004. [Verified pass-005](pass-005-verification.json), [per-bank counts](d5/counts.md), [remaining ranges](d5/unknown.tsv), [lead history](leads.json), [evidence and limits](d5/handoff.md). R4-action, R4-vector and R4-audio verified as Static generic data by relocated operands, vector boundary and duplicated restore fragment respectively. 120771 code including 29329 observed, 665672 data. Evidence on all 6223 regions. Five isolated possible returns remain. Reused [scenario evidence](scenarios.json) including artificial ending, no new execution. No new toolkit issues found. [NES-01](toolkit-issues.md) remains a nonblocking missing feature. Current-source commentary pending.

## Round 5 — commentary in progress

Input pass-005 verified, percentage reported. R4 leads consumed.

## Round 5 — commentary complete, redirect in progress

Input and output pass-005. [Scope](../commentary/progress.md) covers classified regions. [Verification](../commentary/verification-round5.json) byte-identical with refreshed reading copy. No new IDs during commentary. Redirect starts with [questions](../commentary/uncertainties.md) and d5/handoff.md.

## Round 5 redirect review

Pass-005 unchanged, 786443 / 786448 classified, five unknown. [Ledger](redirect/r5/results) and [rejection review](redirect/r5/handoff.md) compare native return templates, independent transfer pairs and VM overlap into a packed graphics run. No [lead IDs](leads.json) added or updated, zero proposed or accepted. Reused prior scenarios and commentary verification. No new toolkit issues found. [NES-01](toolkit-issues.md) nonblocking. Incomplete pending coordinator review.

## Round 5 — coordinator rejection review and final editorial acceptance pending

Accepted the [R5 reasoning](redirect/r5/handoff.md) for terminal incomplete on pass-005. Compared the [primary ledger](redirect/r5/results), [D5 family counts](d5/results), [R4 branches](redirect/r4/results), [split references](redirect/r4/extra) and current instruction and script sequences. At 48B9C and 5E119 both script changes transfer the caller's return to ReplaceScript. Same-bank versions omit 60 and the branch in the 5E3D0 example accounts for its extra return. There is no consistent exit field. At 782AE and 782BD the packets and loads identify the two columns independently. Both wrappers terminate by transfer, so duplication of a fifteenth byte predicts the same value for copied residue as for a retained native suffix. At 78DF7 an overlapping timed command would direct operation F8 into a packed pair run. That speaks against an active overlapping script only. Both detached data and a native stub like the one at 78B24 still fit. The latter has an independent callback operand, and the D5 fragments have displaced matching sequences or a vector boundary that these cases lack. A live caller is not required, but none of the five has a separate contract or a distinguishing non-code pattern. No remaining supported selector, changed inference or gameplay test separates these alternatives. No new lead IDs. Preserve all five unknowns. Final current-source editorial check and archive document inventory pending.

## Round 5 — terminal incomplete, pass-005

ROM classification: 100.00% (786443 / 786448 bytes classified; 5 bytes unknown).

[Final handoff](terminal-handoff.md) includes the five offsets and decisions. No lead remains ready. Store and map validation and both rebuilds passed. [Final editorial audit](../commentary/audit.json) reviewed 6228 regions and 7526 units. Reading copy refreshed. [NES-01](toolkit-issues.md) remains nonblocking. The workspace retains the historical phases, evidence and checkpoints. Document choices in archive-options.json preserve handoffs, counts, research plans, conclusions and previous editorial notes. Only superseded copies of phase instructions are marked for omission. No archive, cleanup or publication performed.

## Round 6 — pass-006 disassembly

ROM classification: 100.00% (786448 / 786448 bytes classified; 0 bytes unknown).

The user's round 6 exception permits Manual generic Data only for the following five single-byte gaps. The loaded state matched pass-005 and current.json, and the computed physical complement matched the authorized list exactly before annotation. Each $60 could be a native return or a detached byte. Its meaning and code versus data status remain unproven. CPU aliases assume the indicated PRG bank at $A000.

|File offset|Hex|Length|PRG|Alias|Prior ambiguity|
|---:|---|---:|---:|---|---|
|297884|48B9C|1|36|AB8C|TurnBeforeScript exits earlier or tail calls. No independent suffix entry was established.|
|385305|5E119|1|47|A109|The camera branch skips this suffix after ReplaceScript. Similar setups omit it.|
|492206|782AE|1|60|A29E|The tens packet and wrapper already account for the transfer and return path.|
|492221|782BD|1|60|A2AD|The repeated ones suffix fits both copied residue and a redundant return.|
|495095|78DF7|1|60|ADE7|The overlapping script dispatch into packed graphics leaves both a detached byte and a callback possible.|

Evidence-backed coverage remains 786443 bytes, comprising 29329 Observed code, 91442 Static code and 665672 Static data. The five Manual fallbacks bring data to 665677 bytes. IDs 6224–6228 carry zero confidence, no label and no execution view. All 6223 earlier regions matched pass-005 exactly. The 6228 current regions partition the image without gaps or overlaps. No new gameplay, reachability claims, research or lead changes.

Store validation, save, export and checkpoint map validation passed. The fresh pass-006 rebuild matched input/game.nes byte for byte. State, current and checkpoint maps share SHA256 65e681b009c4fd63b84165b6b8f81bf427950a605b727dc55c4ca6db109a6ff5.

[Per-bank counts](d6/counts.md) · [Application log](d6/apply.log) · [Verification](pass-006-verification.json) · [Prior assessment](terminal-handoff.md) · [NES-01](toolkit-issues.md) remains nonblocking.

## Round 6 — commentary in progress

Input pass-006, percentage reported. The coordinator independently compared all pass-005 regions, the five Manual annotations, physical coverage and checkpoint hashes. No lead IDs consumed or produced. The generated assembly differs only in five added comment blocks and spacing. Preserve the pass-005 commentary and reconcile review records against the new frozen inputs.

## Round 6 — commentary accepted, redirect closure in progress

Input and output pass-006. The [commentary handoff](../commentary/progress.md), [strict audit](../commentary/audit.json) and [verification](../commentary/verification.json) confirm full review and byte-identical rebuilding. The coordinator matched the 6,228 physical ranges, IDs, kinds and evidence to the map, checked 7,526 reviewed units, resolved code names and confirmed the entire current assembly in the reading copy. No lead changes or deferred ranges. Redirect is limited to handoff review under the user's exception.

## Round 6 — terminal handoff under the authorized exception

ROM classification: 100.00% (786448 / 786448 bytes classified; 0 bytes unknown).

[Redirect closure](redirect/r6/handoff.md) and [retained final conclusions](round-6-handoff.md) supersede the pass-005 stopping status. Pass-006 unchanged on input and output. No new or updated lead IDs, no additional bytes proposed or accepted in redirect. All 18 earlier leads remain verified. The R5 review still supports ambiguity at the five exact Manual positions above. Only 786443 bytes have structural evidence.

Revalidated the store and both maps, all 97 bank and header rows, refreshed reading copy and audit against the current source digest. Both checkpoint and editorial rebuilds matched the input. [NES-01](toolkit-issues.md) remains one nonblocking missing feature. No new issues. Reviewed scripts/archive.py and accounted for all 59 Markdown files, including 35 additional selections and 15 superseded instruction copies marked for omission. Archive options retain the five-byte authorization and game profile. No archive, cleanup or publication.
