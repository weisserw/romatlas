# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 · pass-001 · structural closure

No incoming lead IDs. [Scenario ledger](scenarios.json) records evidence windows, inputs, exact patches and incremental fetch gains. [Saved branch](pass1/batter.snap) verified by import at frame 1439. The original 180-frame continuous trace timed out and supplied no classification. The successful timeline uses brief windows with aggregate_dropped zero and all detail intentionally discarded at capacity zero. [Session helpers](pass1/session.py) extract accepted ROM contexts. New sessions must import the branch or replay the route. The exploratory scripts wrote files once and are retained for inspection, not for rerunning over existing evidence.

- Verified reset $F000 and NMI $F05B from the last six PRG bytes at file $1000A, including IRQ alias to reset. [Static discovery](pass1/vectors-discovery.log) from initial slots 0/1/6/7, budget 3000, terminates conservatively on mapper writes. [Graph](pass1/graph.py) expands from inspected entries and execution windows. [Core helper](pass1/core.py) uses the configured toolkit opcode table. All helper PRG indices add $10 to become file offsets. [Annotation definitions](pass1/build.py) record exact boundaries. All 14,585 instruction spans are disjoint. CPU $DFFF straddles fixed banks 6/7 and is counted bytewise.
- MMC3 register 7 via $F28A/$F29C maps banks 1/2 at $A000 for logic/audio and $F2AE/$F2B4 restore the shadow. $F0FD sets up 4/5/6/7. Register 6 helpers $F2BB/$F2C8 and bank 1 $B430/$B43D exchange rosters/screens (0) and graphics (4). Fixed-bank static views leave changing slots unresolved. $F923 dispatches through $23 from object directories $9E5E and $9E82. Their terminated object lists, doubled selectors, repeated state-indexed JMP patterns, handlers operating on the same work records and contiguous return paths bound the directories. The $C763 directory includes a null slot, excluded as a target.
- Inline call barriers verified from stacked return manipulation and PPU consumers. $F35C/$F40F and bank 1 $B44A take terminated records. $F3A7/$F447 and bank 1 $B482/$B4CB skip two pointer bytes. 95 such operands/streams were separated. Conditional skips over data were reviewed individually. In particular $B9DA retains nonzero Y=5 flags across STA, and $AF9C skips team tile pairs whose values plus two remain nonzero. Indexed references, tile rows, repeated records, sound command patterns and homogeneous tails support data classifications even where subformats remain uncertain.
- Static-only routines include bank 1 $B58C decimal split matching $F339, fixed $EA7A call wrapper, $F1CE PPU shadow update and paired controller utilities $ECA5/$ECC0 behind the immediately returning $ECA4/$ECBF hooks. No natural use inferred. Review the three padding bytes at physical $4013/$4017/$F020 as a group. Each ends an absolute jump stub. Audio uses four-byte slots, and the reset trampoline $EFDC explicitly jumps back past the third $EA to $F011. Unlike the three fall-through NOPs at $EFFA, no fall-through reaches these bytes. Checked incidental $F010 words against instruction boundaries and sprite records. The padding inference does not claim an original assembler directive.
- Broad progression includes natural contact and [foul](pass1/run.png), plus an artificial side change, game over and final sports report. Additional play is unnecessary for structural coverage. Unknown complement empty. Remaining work is whole-source commentary and independent review of roles and boundaries, especially inferred padding, inline barriers and alternate bank views.

[Map](../maps/pass-001.json) and [byte-identical verification](pass-001-verification.json) passed. No toolkit issues found. See [report](toolkit-issues.md).
|Physical unit|Code|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|
|iNES header|0|16|16|0|
|PRG 0|0|8192|8192|0|
|PRG 1|6712|1480|8192|0|
|PRG 2|712|7480|8192|0|
|PRG 3|0|8192|8192|0|
|PRG 4|0|8192|8192|0|
|PRG 5|7800|392|8192|0|
|PRG 6|7808|384|8192|0|
|PRG 7|6944|1248|8192|0|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|


## Round 1 · commentary review

The [reading edition](../commentary/source/game.asm) keeps the audio jump-slot NOPs and the reset pad separate from executable warm-up NOPs. The reset jump returns to $F011. Return-adjusting video calls agree with all 95 inline boundaries. Bank-zero screen sources and bank-four layout reads have distinct names even when their CPU addresses coincide. The null field-ball slot remains a zero word. A shared duration read at $E23B and the overlapping sound state at RAM $0735 are explained in [limits](../commentary/uncertainties.md). Neither supplied conflicting code evidence or a new structural proposal. No incoming or outgoing lead IDs.

## Round 1 · redirect

[Cross-check and handoff](redirect/r1-crosscheck/findings.md) with [reproducible checks](redirect/r1-crosscheck/check.py). The complete structural checkpoint stands. Two source wording clarifications concern field-ball initialization and result requests.
