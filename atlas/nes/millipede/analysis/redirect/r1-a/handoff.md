# Round 1 redirect, pass-001

[Plan](plan.md), [state](../../state.json), [commentary verification](../../../commentary/verification.json), [source](../../../commentary/source/game.asm), [check](check.py) and [results](check.log). Run python3 analysis/redirect/r1-a/check.py from workspace. Internal state and checkpoint SHA-256 1fd975f4dee8a3b62952dd8e8101da4fc095848e854dbb44b7fffb24eddde2aa. Physical complement [] for header, PRG0, PRG1 and CHR. All 24592 bytes covered by evidence. Proposed 0, newly accepted 0. NROM [0,1,0,1], hex CPU ranges below inclusive. Physical PRG offset = CPU minus BFF0, lower alias CPU minus 4000. Static except where indicated.

## Flow and competing interpretations

Computed direct successors across all 6080 generated instructions with command table expansion. Only F2C4 and FB3A have syntactic fallthrough to data. CLC forces BCC over the F2C6 stream. At FB31 LDA #2 forces BNE, STA preserves Z clear at FB3A. FB35 would instead reach FB3C, but has no independent incoming edge or matching PRG word. Its immediate-load alternative pairs with the common store. Speculative decoding beyond that store conflicts with the six burst period bytes (FB3B..40, countdown 23..1 shifted twice), then the note pairs. Preserve existing split. FFF0 remains inside FF fill with no supported IRQ routine. Neither target nor valid decoding supplies that contract.

Only eight instructions lack paths in this syntactic graph. D14F..59 writes the same paired fields as D15A before D19C, F9CE..D0 matches F9E5's other-channel prefix and F9FC..FD supplies Y before the shared shift chain as the shorter caller does. No direct word hits for D14F or F9FC in either mirror. Both apparent lower-alias F9CE words are accidental (CE0E across JMP operand and LDA opcode, FBE5 DEC operand pair with opcode). These contracts support static code, with no actual caller established. No other indirect JMP or unreviewed source gap. No evidence for a computed secondary dispatcher. Repeating arbitrary entry tests would not identify callers.

## Commands and display

Source lines 2844, 6824, 7237 and 7408. QueueAward's three posts use AwardFlags (physical 453..477 decimal, only 0 or 8), player 0/1 and OR #$10, followed by 30/F9 and 40/HUD. ShowAward adds 0 or 12 to indices 0..11, repair uses 24 and blast 8. Player setup seeds 1 and 0, recovery masks with 1. Pair ring wraps after 23 and posts only to empty slots. EF15 dispatch returns via stacked EED8 to EED9. Thus F15B adjusts a signed packed field, F24F compares against record (F9 wraps reference to zero and scans back), EF8D formats HUD. C002 provides F157 negative adjustment contract, but these producers cannot select high nibble 2. Existing handler code remains supported.

NMI flushes before phase work and drains unless video busy. C008 descriptors cost width+3 each. Award masks 18/1C cost 18/27 decimal bytes, setup masks 1A/1F cost 23/37. Repeated awards alone can exceed 62 bytes, but QueueNumber then discards the helper return and RTS resumes QueueHud before PLA. QueueBlock would instead consume saved Y and X as a return address. No proof of a reachable overflowing block. [Natural test](video.py) via PYTHONPATH=analysis python3 analysis/redirect/r1-a/video.py samples F076 before CMP (A, since reserved digit span may exceed X). [Log](video.log) gives frame count, RAM 60..69, sample count, max and threshold hits. No drops, no threshold hit. Synthetic length corruption adds no evidence on normal overflow. No separate terminal route in [prior progression](../../scenarios.json) beyond the tested loop and Game Over.

## Audio extents

Lines 7665, 7700 and 8177 onward. Four direct nonzero tune writes (C8E7, C9E9, D0BA, D2FB). Header cursors plus duration base and packed index (bit zero moved to bit two, original bits seven and six below) allow uninterrupted tick simulation. First voice uses negative duration prefixes. Pulse two zero ends before triangle on that tick. Inclusive reads, tick zero first, conditional on no interruption.

| Request | Pulse two including zero | Pulse one | Triangle | Stop tick |
|---|---|---|---|---|
| 01 | FE79..FE85 | absent | absent | 126 |
| 02 | FF72..FF7A | absent | absent | 45 |
| 04 | FF7B | absent | absent | 0 |
| 08 | FE86..FEC6 | FEC7..FF4A | FF4B..FF71 | 1008 |

FF7B doubles as loop offset base. After CCD9 clears FC, DFC7/E0EC/E328 OR bits 02/08/04. Highest bit selects offset 03/0C/08 from FF7B relative to FF7C, reaching FF7F..83, FF88..8E or FF84..8E including zero. FF8F..90 resembles another note and zero, no identified selector. FF91 duration base only needs indices 1 and 2 here. No conflicting code. FadeSecond at FC49 is read as a control byte at restart and executed by effects. The chirp's CMP #8 then LSR restricts indexed reads to FA1A..1D, leaving FA1E consistent with the level progression without demonstrated selection. Preserve data classification. Editorial refinement of the tune comment is warranted, with uninterrupted timing assumption. No additional disassembly lead.
