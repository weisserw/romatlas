# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 · pass-001 · incomplete

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

38764 code and 223393 non-code bytes including the header. All 903 regions have evidence. 5,494 distinct ROM instruction starts covering 10,923 bytes were observed across natural and edited samples. Reachability beyond those samples remains separate. No supplied leads. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both validate and rebuild identically. Internal map.validate, save and export succeeded. [Map](../maps/pass-001.json) and [source](../generated/pass-001/game.asm). One nonblocking controller API validation bug in [toolkit report](toolkit-issues.md).

|Physical 8 KiB PRG bank|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|0|0|8192|8192|0|
|1|0|8192|8192|0|
|2|0|8192|8192|0|
|3|0|8192|8192|0|
|4|0|8192|8192|0|
|5|0|8192|8192|0|
|6|0|8192|8192|0|
|7|0|8192|8192|0|
|8|0|8192|8192|0|
|9|0|8192|8192|0|
|10|0|8192|8192|0|
|11|0|8192|8192|0|
|12|0|8192|8192|0|
|13|0|8192|8192|0|
|14|0|8192|8192|0|
|15|0|8192|8192|0|
|16|0|8192|8192|0|
|17|0|8192|8192|0|
|18|0|8192|8192|0|
|19|0|8192|8192|0|
|20|0|8192|8192|0|
|21|0|8192|8192|0|
|22|0|8192|8192|0|
|23|0|8192|8192|0|
|24|7357|835|8192|0|
|25|5738|2454|8192|0|
|26|3461|4731|8192|0|
|27|0|8192|8192|0|
|28|6634|1558|8192|0|
|29|7836|356|8192|0|
|30|6765|1425|8190|2|
|31|973|7218|8191|1|

[Scenarios](scenarios.json) give frame budgets, presses, releases, screenshots and RAM edits. Natural samples progressed from demo/menu to riding and throws, with cumulative sampled ROM and RAM instruction totals in the trace summaries rising from 739 to 1,261 to 5,089 on the controlled route. Hard Way, report and victory were RAM-assisted. The Hard Way sample had 3,889 instruction starts, the terminal sample 906, with overlap. Zero detail capacity deliberately discarded instruction events, aggregate drops zero. Clear trace and replace controller set after restore. Frame steps used 100M CPU tick cap and 100s timeout, reached requested frames. No current evidence need for another lengthy ride.

Remaining physical offsets $3CBE2, $3D340, $3E385 are each a solitary $60. Fixed CPU $CBD2, $D330, $E375. No direct edges located. Redirect should compare the adjacent routine contracts, exits and any indirect or return-address references before assigning a role. See [investigation](investigation.md).

### R1 evidence and handoff

- [Discovery](r1-discovery.json) starts with the fixed-bank vectors CA2E/CA69/CA68. Reset disables rendering, waits for vblank and enters E376. IRQ returns immediately. NMI selects 13 before $9471. $E20E seeds task $8193 bank 14. [Traversal](r1cfg.py) extends the conservative discovery using decoded successors, trace coverage intersected with contexts, task contracts and inline barriers. For UxROM selector n the windows are [2n,2n+1,30,31]. Fixed-only static code leaves low slots unspecified. No RAM PC or speculative fallthrough through $CA95 payloads counted. This dispatcher pulls the return address, adds three, reads a little-endian target plus bank and restores the original selector after return. All 94 call records separated.
- Bank 12 $A391 and $A435 use object type times three to install reaction and spawn tasks. Two adjacent 64-slot arrays starting $9D9C/$9E5C, including zero slots. $A395 compares with $40. The handlers use $FB-relative fields, matching delay/termination calls and repeated object-animation contracts. Traversal produced disjoint official instruction sequences terminating or rejoining other paths with clustered indexed tables in between. Separate static routines at physical $3145E, $318FB, $31AED, $327C3, $330FD use the same task animation/update loops. $34BA2 builds and updates a timer task, $35004/$3505E/$350BF sequence noise or pulse effects with waits. $3BCF2 uses the banked reader to form an index. $3CC19/$3CC7B are linked-list splice and empty tests. $3D35F initializes PPU transfer arguments. $3E22D/$3E246/$3E267 operate on queue count at offset four and call scheduler primitives. Those boundaries follow complete entry setup through return or tail transfer. Actual use unresolved.
- [Annotation recipe](r1map.py) applies only to the initial empty map. Directory length $7E and each of 35 distinct map targets independently checked by dimensions and exact counted extent. Tile planes, sparse route rows, compressed masks, FF tails, paired motion records and printable strings inspected against surrounding graph. Bank 13 $8F6D programs $4012/13 from four fixed descriptors. Details and limitations are in the region evidence. Both scripts are historical and should not be run against later maps.
- Controller handling corrected during this pass. Early singular-button probes were neutral, including attract mode. [Scenarios](scenarios.json) records effective inputs. A duplicate frame capture at neutral frame 731 and snapshot limit after e2002 affected only extra captures. Reused earlier snapshots and direct frame writes. Each r1 trace JSON contains summary, context and coverage pages, with snapshots reproducible by replay. Artificial win includes $83CF day comparison and $83D9 route comparison, corroborated by the selected final frame. No natural route to the ending established.
- Three singleton return-shaped bytes remain. $CBD2 and $D330 follow other returns. $E375 follows a tail jump. Ordinary decoding or the absence of execution is insufficient. This easy-gain review did not establish caller-independent linkage to surrounding routines. No other gaps or active leads. Commentary should review all current source independently before redirect.

## Round 2 · pass-002 · disassembly handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Verified pass-001 state and exact physical unknown complement `[[248802,1],[250688,1],[254853,1]]` before editing. User waived structural proof only for these three bytes. Applied map.annotate as generic Data with Manual provenance and zero confidence at bank 30 $3CBE2 ($CBD2), $3D340 ($D330) and bank 31 $3E385 ($E375). Each $60 remains ambiguous between an RTS and a literal per [prior review](redirect/r1-stack/review.md). Meaning and reachability unknown. [Leads](leads.json) remain conditional. No new research, gameplay or execution evidence.

All 903 prior regions unchanged. Header 16 classified, 0 unknown. Each PRG bank 0–31 has 8192 classified, 0 unknown. Internal validation passed, saved state matches [export](../maps/current.json), and [pass-002](pass-002-verification.json) validated and rebuilt byte-identically. [Toolkit issue NES-001](toolkit-issues.md) remains nonblocking. Commentary handoff pending.

### Final disposition

The [pass-002 source review](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed. Redirect found no change to the earlier rejection rationale. Coverage is complete under the user exception. Structural evidence covers 262,157 bytes. The three Manual entries remain unresolved as code versus data.
