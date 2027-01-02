# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 • disassembly active
Input initialized workspace, no baseline or leads. Sequential worker D1 assigned.

## D1 • Thunder & Lightning • incomplete

Verified baseline then pass-001, followed by **pass-001-motion** for a label correction after checking the two-component speed calculation. Use [latest verification](pass-001-motion-verification.json), [map](../maps/current.json) and [source](../generated/pass-001-motion/game.asm). map.validate succeeded. Whole ROM rebuilt byte-identically with SHA-256 bdb3942aca1a0564ec5180d98e5a912d61ceae7706a54c6299ae174e166e67a8. Map SHA-256 0f8317016cb9bdde16375f948282372abae392a17f5c301c39d489692ff9717a. No incoming leads. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Scenarios](scenarios.json) and [gameplay](gameplay.md) cover solo, simultaneous, cloud encounter, late play, round 30 clear and Game Over. The last three use explicit RAM edits. Observed coverage in this map is 8,049 code bytes. Static structure includes copied banks, state dispatch, screen lists, stage and sound assets. See [ledger](investigation.md) for evidence. Remaining ranges lack direct branches in reviewed control flow. Redirect can compare the split reset-like trailer across banks, duplicated exit opcodes and the sound register skip path. No ordinary gameplay extension currently singles out these fragments. Commentary should cover all physical copies and distinguish the sound test from game logic.

ROM classification: 99.96% (163788 / 163856 bytes classified; 68 bytes unknown).

Internal counts include the 16-byte classified iNES header. PRG banks are physical 8 KiB units. CHR is Image data.

|Bank|Code|Data incl. Image|Classified|Unknown|
|---|---:|---:|---:|---:|
|PRG 0|4959|3233|8192|0|
|PRG 1|4252|3939|8191|1|
|PRG 2|3144|5045|8189|3|
|PRG 3|2368|5824|8192|0|
|PRG 4|4959|3233|8192|0|
|PRG 5|4252|3939|8191|1|
|PRG 6|3144|5045|8189|3|
|PRG 7|2368|5824|8192|0|
|PRG 8|7543|646|8189|3|
|PRG 9|824|7343|8167|25|
|PRG 10|3144|5045|8189|3|
|PRG 11|2368|5824|8192|0|
|PRG 12|4959|3233|8192|0|
|PRG 13|4252|3914|8166|26|
|PRG 14|3144|5045|8189|3|
|PRG 15|2368|5824|8192|0|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|
|Total|58048|105740|163788|68|

Residual file offsets in hex, inclusive

- 035E7–035E7 (G0 $B5D7)
- 047B0–047B2 (G0 $C7A0)
- 0B5E7–0B5E7 (G1 $B5D7)
- 0C7B0–0C7B2 (G1 $C7A0)
- 10250–10250 (G2 $8240)
- 10B10–10B10 (G2 $8B00)
- 10F70–10F70 (G2 $8F60)
- 13FEC–14004 (G2 $BFDC)
- 147B0–147B2 (G2 $C7A0)
- 1B5E7–1B5E7 (G3 $B5D7)
- 1BFEC–1C004 (G3 $BFDC)
- 1C7B0–1C7B2 (G3 $C7A0)

Observed instruction bytes by evidence file, first attribution in alphabetical order

r1clear 2142, r1natural 1650, r1stage16 2805, r1stage30 150, r1two 1302

### Round 1 commentary active
C1 input pass-001-motion, 68 unknown, D1 percentage announced. No prior commentary.

### Round 1 commentary handoff

C1 reviewed all current source on pass-001-motion. Original 701 regions retained, 2,183 unit records, 68 unknown bytes explained without classification. Fresh commentary verify matches the input, see c1-verified.json. Reading copy refreshed. Source examples in commentary/source/game.asm include the bank-call stack at line 9237, stage expansion at 23808 and 23989, signed satellite rotation at 21793, NMI queue service at 8584 and edge restoration at 8883. See commentary/progress.md and commentary/uncertainties.md for the complete handoff, limits and redirect questions. Editorial audit remains pending.

Coordinator checked collision probe grouping, nibble/event dispatch, storm coordinate generation and trap cloning in the reading copy. No outstanding C1 repair. No formal leads consumed or produced.
### Round 1 redirect active
R1 starts from pass-001-motion and C1 questions.

### R1 redirect • pass-001-motion

[Findings](redirect/r1-fragments/handoff.md) and [exact complement](redirect/r1-fragments/check.txt). D1 lacked incoming edges. Reassessed the trailer by split reset correspondence, timer JMP by shared register contracts, and effect tails by repeated group boundaries. [Leads](leads.json) propose 62 bytes plus 3 lower-confidence RTS candidates and a DMC data refinement. $B5D7 remains ambiguous in three copies. No map changes. Still 68 unknown and 8,049 observed code bytes. No toolkit issues found, see [report](toolkit-issues.md).

R1 produced reset-remnant, timer-tail, effect-returns, dmc-windows and deferred flash-end.
### Round 2 disassembly active
D2 input pass-001-motion, R1 batch above.

### D2 • pass-002-fragments • incomplete

Input pass-001-motion. [R1 comparisons](redirect/r1-fragments/check.txt), [review](redirect/r1-fragments/handoff.md), [D2 checks and annotations](d2map.py), [lead history and exact intervals](leads.json). Restored internal state and used bank-aware analysis.decode. Accepted 61 Static code and 4 Static data bytes. All 714 classified regions have evidence. No new fetch or reachability claims. Reused 8,049 Observed bytes and the [solo, pair, cloud, final and terminal routes](scenarios.json). Alternation shares the stage engine and no distinct boss or credits path was indicated. No additional gameplay or artificial edits would discriminate these structural remnants.

* **reset-remnant** verified (+50). G2/G3 $BFDC–DD match the truncated STA operand at $FFA8, immediately after the wait RTS. A BPL into the middle of channel gating cannot explain the ten-byte reset correspondence. $BFDE–E5 duplicates the frame write and jump to $8003 (G2 needs a return stack). The five-store loop ends at RTS with a stable destination contract. $BFF1 and $BFF4 mirror $FFCA and $FFCD and agree with the low 14 bits of the two boundary interrupt words. No historical reset alias or bank continuity across mapper writes assumed.
* **timer-tail** verified (+12). All copies contain the exact $C789 JMP inside the independent gap between JMP $C7B5 and branch landing $C7A3. $C7BA reloads X from $E1 and saves $EA/B to $07B5/6,X then returns. A data triplet would duplicate a local exit with exactly the available inputs.
* **effect-returns** verified (+3). Lower confidence. The three distinct nested groups alone end their handler sections with a second RTS. Each lies on a 32-byte boundary immediately before a setup helper called within that same group ($80A4, $8ABF, $8ED8). Compare the established empty exit $8071 immediately before JSR target $8072. The dispatchers preserve subroutine frames. A separator would leave each next entry one byte past alignment and depart from the local zero/FF fill convention. Together this favors repeated empty exits. No selector established. Revisit if a competing marker convention emerges.
* **dmc-windows** verified (+0). $DB30 names $C33D. F3 00 and F3 01 at $D038 and $D062 select $CC63 pairs for $4012/13. $C000+64A and 16L+1 give $E900–ECF0 and $ED00–F130, independently of zero content. Isolated 15 zeros between windows. No claim of full playback.
* **flash-end** blocked (+0). G0/1/3 $B5D7 is one duplicated module boundary. The flash routine ends on a subroutine frame. Neither the paired stubs and interrupt words at $BFF1 nor the recurring subroutine layout in G2 applies. RTI and a trailing constant remain viable. Reopen on an independent interrupt layout or data convention. Forcing PC cannot distinguish these.

map.validate passed. [Checkpoint](pass-002-fragments-verification.json) verified [source](../generated/pass-002-fragments/game.asm) byte-identically with input SHA-256 bdb3942aca1a0564ec5180d98e5a912d61ceae7706a54c6299ae174e166e67a8 and [map](../maps/pass-002-fragments.json) SHA-256 1fa96c23c527521219ae8f3906a4165780f88d6c73e9c3f0e1040a70c9254a25. [Toolkit report](toolkit-issues.md) — no toolkit issues found. C2 should cover the split sound windows, new static fragments and the three unresolved singletons.

ROM classification: 100.00% (163853 / 163856 bytes classified; 3 bytes unknown).

Internal counts include the 16-byte classified iNES header. PRG banks are physical 8 KiB units. CHR is Image data.

|Bank|Code|Data incl. Image|Classified|Unknown|
|---|---:|---:|---:|---:|
|PRG 0|4959|3233|8192|0|
|PRG 1|4252|3939|8191|1|
|PRG 2|3147|5045|8192|0|
|PRG 3|2368|5824|8192|0|
|PRG 4|4959|3233|8192|0|
|PRG 5|4252|3939|8191|1|
|PRG 6|3147|5045|8192|0|
|PRG 7|2368|5824|8192|0|
|PRG 8|7546|646|8192|0|
|PRG 9|847|7345|8192|0|
|PRG 10|3147|5045|8192|0|
|PRG 11|2368|5824|8192|0|
|PRG 12|4959|3233|8192|0|
|PRG 13|4275|3916|8191|1|
|PRG 14|3147|5045|8192|0|
|PRG 15|2368|5824|8192|0|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|
|Total|58109|105744|163853|3|

Residual file offsets in hex, inclusive

- 035E7–035E7 (G0 $B5D7)
- 0B5E7–0B5E7 (G1 $B5D7)
- 1B5E7–1B5E7 (G3 $B5D7)

Observed instruction bytes by evidence file, first attribution in alphabetical order

r1clear 2142, r1natural 1650, r1stage16 2805, r1stage30 150, r1two 1302

### Round 2 commentary active
Input pass-002-fragments, C1 frozen on pass-001-motion. D2 percentage announced.

C2 preserved C1 at round-1/commentary, reviewed all 717 regions and 2,199 units on pass-002-fragments. [Handoff](../commentary/progress.md), [verification](c2-verified.json). Reading copy checked for staged board unpacking, timer commit versus register writes, detached startup and five-store loop. Source hashes verified. No new lead IDs.
### Round 2 redirect active
R2 input pass-002-fragments, flash-end.
R2 [plan](redirect/r2-flash/plan.md) compares independent module endings and indexed or transformed references against the new D2 contracts.

R2 completed on pass-002-fragments. [Rejection review and exact complement](redirect/r2-flash/handoff.md), [tests](redirect/r2-flash/test.txt), [counts](d2counts.md). Flash-end updated, zero added or proposed, zero accepted. Three unknown $40 bytes remain at file $035E7/$0B5E7/$1B5E7. Rebased matches occur within audio streams. The three copies share a single module ending with no independent RTI or data convention. No actionable continuation, no new execution, editorial acceptance pending. [Toolkit report](toolkit-issues.md) • no toolkit issues found.

## Terminal handoff • incomplete after R2

ROM classification: 100.00% (163853 / 163856 bytes classified; 3 bytes unknown).

The percentage rounds up. [pass-002-fragments](pass-002-fragments-verification.json) remains current. 58,109 code bytes including 8,049 observed, 105,744 non-code bytes. [Bank counts](d2counts.md), [lead history](leads.json), [scenarios](scenarios.json). Late play through Game Over used RAM edits. The terminal record and observed ending give no further distinct milestone to pursue.

Coordinator reviewed [R2](redirect/r2-flash/handoff.md), its test script and output, R1 comparisons and the current flash caller, exit, vectors and effect stubs. Physical $035E7, $0B5E7 and $1B5E7 are copies of one $40 at CPU $B5D7, after an RTS and outside the following FF run. That caller excludes fallthrough only. An independent interrupt frame would make RTI viable, but the copies supply no independent placement evidence like the vector pair or aligned same-frame G2 exits. A leftover literal remains equally plausible. Indexed and transformed references fail to support the examined data and entry conventions. This does not exclude arbitrary synthesized pointers. No grounded distinguishing test remains. Reopen flash-end on independent layout, interrupt or read evidence. No ready leads or interrupted work.

Store and portable map validation passed. [Editorial audit](../commentary/audit.json) passed for all 717 regions and 2,199 units. [Current reading copy](../commentary/reading-after.asm), [editorial findings](../commentary/editorial-audit.md), [byte-identical verification](../commentary/verification.json). [Toolkit report](toolkit-issues.md) — no toolkit issues found. The archive selection preserves both redirect records, earlier commentary findings and counts. Only duplicate instructions and the copied D1 scratch handoff are omitted. No archive or publication executed.

## Round 3 disassembly • pass-003-manual

ROM classification: 100.00% (163856 / 163856 bytes classified; 0 bytes unknown).

Explicit user batch authorization permits generic Data with Manual provenance and unknown meaning only for the exact residual complement of pass-002-fragments. Independently checked all physical offsets including the header against the restored store and matched the previous checkpoint. The gaps were exactly `[[13799,1],[46567,1],[112103,1]]` in decimal offset and length.

|Inclusive file range|PRG bank|Group and effective PRG slots|Region ID|
|---|---:|---|---:|
|$035E7–$035E7|1|G0 [0,1,2,3]|715|
|$0B5E7–$0B5E7|5|G1 [4,5,6,7]|716|
|$1B5E7–$1B5E7|13|G3 [12,13,14,15]|717|

Each $40 at CPU $B5D7 follows RTS and precedes an FF run. The copies share one module ending. RTI on a separate interrupt frame and a leftover literal both remain plausible. [R2 evidence](redirect/r2-flash/handoff.md) still applies. The [flash-end lead](leads.json) remains blocked pending independent layout, interrupt or read evidence. No ready leads. No new research, gameplay or execution claims.

Three unlabeled map.annotate additions have confidence 0.0 to express unresolved structure. All 714 prior records are unchanged. The total includes 163,853 evidence-backed bytes and three manual exceptions. Code remains 58,109 bytes including 8,049 observed. Non-code totals 105,747 including Image and the header. [Verification](pass-003-manual-verification.json) passed after store validation, save, portable export and validation. The rebuilt ROM is byte-identical and the input hash is unchanged. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Current source awaits round 3 commentary.

[Fallback record and bank counts](fallback.md)

### Round 3 commentary active

Input pass-003-manual. D3 percentage announced. Carry C2 from pass-002-fragments and reconcile the three new regions.

C3 completed on pass-003-manual with the same map. [Handoff](../commentary/progress.md) covers 717 regions and 2,199 units with [byte-identical verification](../commentary/verification.json). Coordinator checked probe indexing, audio command selection, saved and fresh boards, trap release and the changed singletons. No leads consumed or produced.

### Round 3 redirect closure

Input pass-003-manual and C3. Reuse R2 with the authorized exception. No further research requested.

[R3 closure](redirect/r3-closure/handoff.md) on unchanged pass-003-manual. No ready leads consumed or produced. [flash-end](leads.json) remains blocked as a structural inference. Its three bytes are covered by the explicit exception. No new execution or research.

## Terminal handoff after R3 under the user-authorized exception

ROM classification: 100.00% (163856 / 163856 bytes classified; 0 bytes unknown).

The [current map](../maps/current.json) covers the whole image. 163,853 bytes have structural evidence. The other three are [Manual Data with unknown meaning](fallback.md) at decimal offset and length pairs `[[13799,1],[46567,1],[112103,1]]`. The user authorized these entries despite unresolved RTI versus literal ambiguity. The exception supplies no new evidence for either interpretation. See [bank totals](fallback.md), [gameplay](gameplay.md) and [scenarios](scenarios.json). Of 58,109 code bytes, 8,049 were observed. Later play and the ending used RAM edits.

The store and portable map validated. The [checkpoint](pass-003-manual-verification.json) and [current source](../commentary/verification.json) rebuilt byte-identically. The [strict audit](../commentary/audit.json) passed on 717 regions and 2,199 units. Source digests match. [Reading copy](../commentary/reading-after.asm), [editorial findings](../commentary/editorial-audit.md), [remaining uncertainties](../commentary/uncertainties.md). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Checked [archive options](../archive-options.json) against scripts/archive.py and all 30 Markdown files. The 13 additional selections retain prior handoffs, findings and the exception. Seven omissions are duplicate instructions or the D1 scratch handoff already in this record. The US title, year and carrier mechanic agree with the sources in gameplay.md. No archive, cleanup or publication performed.
