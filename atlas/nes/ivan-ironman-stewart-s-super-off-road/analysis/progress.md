# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input initialized workspace 9df35978…117d, no previous checkpoint or leads. Inspect and baseline pending.

## Round 1 — pass-001, structural pass complete

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

[Baseline](baseline-verification.json) created once and byte-identical. [Internal state](state.json) validated via map.validate, exported to maps/current.json. [Pass verification](pass-001-verification.json) confirms validation and byte-identical rebuild of [pass-001](../maps/pass-001.json), SHA256 a893acb2400c7be308c67315b549674a9972376abd80be0fcce0c7dcac720281, ROM SHA256 9df35978b97053c8209b5933d37a6879206cd0106b68b60b4f104efe755a117d. [Assembly](../generated/pass-001/game.asm) awaits full commentary and editorial review. Structural evidence on 576/576 regions. No unknown complement. No incoming lead IDs, failed leads or pending classification proposals. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Evidence

File offsets include 16-byte header. AxROM 32 KiB window w maps physical banks [4w..4w+3]. Each $FFFA vector triple selects $FFEC NMI, $FFE4 reset and window-local RTI. Reset stores 3 then continues at w3:$FFE9 to $F7C3. Other $FFE9 JMPs point back to reset as structural mirrors only. The $FFC8/CC/D0 services put X in $22, save the local window, switch via STA absolute,Y and continue in another window at $FFDB. JSR $8000 dispatches through ($22) to consecutive three-byte JMPs with $23=$80. The matching PLA/TAY/store restores the caller for RTS. These fixed contracts underpin static paths independent of selection. The w3 NMI copier $FF7C installs one of five $FF87 words into ($00), destinations consistent with RTI or frame handlers resetting stack and resuming game logic.

[audit.py](d1/audit.py) exercised discovery with explicit contexts, max 20000, no budget exhaustion, 1491 candidates and six indirect diagnostics, first 1000 checked against independent graph. [graph.py](d1/graph.py) checks full static closure with local toolkit opcode descriptors, observed roots and service contracts, stopping at transfers. No conflicting overlaps or unofficial paths. Inline PPU interpreters w1:$8066 and w3:$8BE5 pull the return address, consume commands with operands and jump after $FF. The w0:$F60C channel dispatcher indexes 23 LE handlers, independently supported by channel writes and jumps to shared playback continuations. Additional static islands include file $18CAF (paired 16-bit increment helper beside $18CA8), $1A78E (matching service veneer, selector $0F), $1E29D (default tile $34 falling into PPU clear), $1E3E9 and $1E424 (place-value accumulation and decimal carry, bounded digit/index loops, matching tables and RTS). No natural calls asserted for these. [map1.py](d1/map1.py) contains exact interval evidence and annotations. [refs.py](d1/refs.py), [check.py](d1/check.py) and [scan.py](d1/scan.py) support review of intervening runs for reference targets, code islands and competing entry evidence. Repeated tile planes, escaped streams, address grids, numeric rows, command lists and uniform tails support noncode independently of full record layout. In particular $F615..F678 is all zero. Generic annotations do not establish exact internal subdivision. Revisit any contrary code evidence.

[Routes](scenarios.json) and [RAM contracts](gameplay.md) cover menus, Fandango, shop, Hurricane Gulch, wrap, timeout, podium and final standings. Aggregates in boot2, newgame, race, finish, l3 and endTransit .cov files contain respectively 46, 663, 2116, 1813, 2306 and 1577 unique ROM instruction addresses. Last three RAM-edited. Zero aggregate drops, capacity zero intentionally discarded BankSwitch detail (1,22,172,58,132,50). No frame budget stops in recorded routes. Traced union 3431/12240 instruction starts and 7104/26679 code bytes. All observed addresses fit the static graph. Further driving yielded no new structural gaps. Natural late access and every upgrade, mode and collision remain unverified. Next phase should label routines, branch targets and RAM roles across the complete current source. Use analysis/state.json, never rerun map1.py over later commentary.

| Physical bank | Code | Noncode | Classified | Unknown | Observed code |
|---|---:|---:|---:|---:|---:|
| Header |0|16|16|0|0|
|0|836|7356|8192|0|287|
|1|276|7916|8192|0|67|
|2|203|7989|8192|0|0|
|3|1337|6855|8192|0|877|
|4|703|7489|8192|0|9|
|5|0|8192|8192|0|0|
|6|29|8163|8192|0|0|
|7|1620|6572|8192|0|113|
|8|1554|6638|8192|0|896|
|9|477|7715|8192|0|35|
|10|50|8142|8192|0|0|
|11|51|8141|8192|0|8|
|12|5295|2897|8192|0|1224|
|13|5674|2518|8192|0|494|
|14|4073|4119|8192|0|1619|
|15|4501|3691|8192|0|1475|
|Total|26679|104409|131088|0|7104|

## Round 1 — commentary active

Input [pass-001](d1/handoff.md), no leads. Coordinator verified contiguous evidence coverage and reported 100.00% before commentary.

Round 1 commentary integration on pass-001. The first complete assembly draft verified byte-identical (assembly SHA256 1410c5b73f933f46d49515a8e1b8b60bd38d447835a2e3b1910340b968199499). The second verified with symbolic dispatch words, IRQ/NMI/reset vectors, context aliases and inline display descriptions (assembly SHA256 2e4834b6b3f570276017925085187c845c975b4e265572499ab348ac5609daf4). The map, evidence and known gameplay routes remain unchanged with zero unknown bytes. Review and final reading copy in progress.

## Round 1 commentary — complete on pass-001

[Handoff](c1/handoff.md) and [review](../commentary/review.json) cover all 576 regions, 26,679 code bytes, 104,409 noncode bytes and no unknown ranges. 877 unit slices were checked for complete physical coverage and source locations. [Fresh verification](../commentary/verification.json) byte-identical for ROM 9df35978b97053c8209b5933d37a6879206cd0106b68b60b4f104efe755a117d, source 0d772424de6b2151d44e86f0d2e11fb8659fc53aafa4299ade747b8b3d201e35. [Reading copy](../commentary/reading-after.asm) refreshed. No incoming or outgoing ready leads. [Two operand questions](../commentary/uncertainties.md) for redirect. No changes to execution evidence, classifications or confidence. No toolkit issues found. Editorial audit reserved for final acceptance.

## Round 1 — redirect active

Input pass-001 and [commentary handoff](c1/handoff.md). No incoming lead IDs. Review surface and leader operands and any remaining promising avenues.

## Round 1 redirect complete on pass-001

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

[Handoff](redirect/r1-operand/handoff.md) and [audit](redirect/r1-operand/audit.txt) confirm unchanged 26679 code and 104409 noncode. R1-surface and R1-gate verified by ordinary fetches and separate artificial branch reversals. No structural proposals, accepted changes or ready IDs. Final editorial review should retain dual-use $AB2E and live threshold evidence. [No toolkit issues found](toolkit-issues.md).

## Round 1 — final editorial acceptance active

Input pass-001, c1 and r1-operand. Incorporate R1-surface and R1-gate, check current source and run final audit.

## Round 1 — terminal handoff, whole-ROM classification and editorial acceptance complete

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

[Pass-001](pass-001-verification.json) remains current. The [internal store](state.json), [portable map](../maps/current.json), checkpoint and frozen commentary inputs match SHA256 a893acb2400c7be308c67315b549674a9972376abd80be0fcce0c7dcac720281. Configured store and map validators both returned ok. All 576 physical intervals have evidence. Rechecking the [graph](d1/graph.py) in memory with roots=set() instead of roots=set(obs) retained all 12,240 instructions, matched the exact 26,679 code bytes and missed zero of 3,431 traced starts. The remaining 104,409 bytes are noncode. See [per-bank results](d1/handoff.md). Pass-001 observed 7,104 bytes including artificial routes. [Gameplay](gameplay.md) and [scenarios](scenarios.json) distinguish assisted late races and standings from ordinary play. No claim of exhaustive execution.

[Commentary](c1/handoff.md) followed by [redirect](redirect/r1-operand/handoff.md) produced two verified behavioral findings and zero structural proposals. Final acceptance used R1-gate and R1-surface, with no ready leads remaining in the [ledger](leads.json). The panel store starts at file $1AB3C and its high operand is $1AB3E, verified against the input. [Editorial findings](../commentary/editorial-audit.md) and [uncertainties](../commentary/uncertainties.md) supersede the draft commentary. Intent, some packed data meanings and natural use of alternate entries remain open.

[Final audit](../commentary/audit.json) and [verification](../commentary/verification.json) passed. All 576 regions and 877 unit slices reviewed, with complete interval coverage. [Accepted source](../commentary/source/game.asm) SHA256 1abda69642ccbeefd734d5a3debdbb136c854fac5fee566431de8bb9a30151b9 matches the audit. [Reading copy](../commentary/reading-after.asm) equals fresh source expansion. Rebuilt image SHA256 9df35978b97053c8209b5933d37a6879206cd0106b68b60b4f104efe755a117d matches input. [No toolkit issues found](toolkit-issues.md).

[Archive options](../archive-options.json) checked against scripts/archive.py and the NES profile contract. Four additional handoff and research documents selected. Only d1/counts.md omitted as a verbatim table included in d1/handoff.md. No unaccounted Markdown, no archive execution, cleanup or publication. 23 GiB available at handoff.
