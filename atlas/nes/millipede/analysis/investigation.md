# Investigation ledger

Pass-002 supersedes the initial audio annotations. The round 1 entries below retain the original reasoning.

## Round 1 disassembly, pass-001

No prior lead IDs or new outstanding classification leads. [Map recipe](map1.py) records each interval, label, consumer and inference. It was applied once to the empty store. Do not replay over a populated map. [Verified assembly](../generated/pass-001/game.asm) supersedes the [initial hypothesis list](static1.txt). [Discovery](dis1.py) used C735 reset and C7F1 NMI, fixed [0,1,0,1], 9000 instruction budget, 6011 candidates and 3678 references, no budget stop. FFF0 IRQ word points within FF run with no supported handler. NROM addresses C000..FFFF subtract BFF0 for physical offsets, lower mirror shares bytes. Per-bank counts, checkpoint and verification in [progress](progress.md#round-1-disassembly-handoff).

- One unresolved indirect at EF15. Checked analysis.pointers physical 16 count 4 and EED9 command selector, stacked EED8 continuation, EF19 queue, D4E5 producers. Added F157 sign prefix and F24F through F2C5 score compare. F2C4 always branches back to TYA with carry clear after CLC. The next stream parses precisely to zero. Added D14F fixed size/tile variant with the same paired scratch writes and JMP D19C as both neighbors, F9CE pulse setup (same channel-specific prefix and pitch combination as F9E5) and F9FC decay prefix (TYA supplies minuend for the shift chain, shared tail subtracts fraction from Y). No assertion of callers for these variants.
- Rejected speculative FB3C..FB43 fallthrough into noise and note data. LDA #2 makes FB33 skip the two-byte alternate volume load, STA preserves flags so FB3A branches. FB35 is structurally the paired alternate immediate load into this store, matching the branch-over-load scheme and register use, with no claim of a viable path beyond the store for zero. FB3B doubles as first noise lookup byte for timer values 1..3. FB3C..40 supply remaining five, then descending pairs end before FB4B. Individual selection of the last FA1A series value unproven.
- Initial PRG data runs to reset, with masks, repeated steps, patterned tile records and pointers, eight complete palette commands and 48 aligned wave rows. Generic groups C01C..C19B and C373..C424 retain non-code classification after checking indexed consumers and adjacent anchored layouts. The F143 literal/repeat grammar parses the F2C6, F4B6, F640 and F7C7 streams exactly to the listed terminators. Sound gaps are bounded by returns and fresh entries, or record ends and vectors. Exact internal field and music semantics remain open.
- [Scenarios](scenarios.json) and [gameplay](gameplay.md) distinguish natural and edited execution. Clearing the CCE7 checks and priming the frame counter took CEF2 legitimately within artificial state. Wave8 coverage includes CEF2, CF37, D0FC, D117 and F15B. Wave8 and wave15 combined have 2346 distinct starts covering 4547 instruction bytes, all aligned to accepted code. No execution inference from RAM writes. Game B supplied a clean active-play alternative to Game A's life loss. Same wave machinery and wrapped indices give little additional structural value from repeated play.

## Round 1 commentary

The [reviewed listing](../commentary/source/game.asm) separates the early mixed tables into sprite layouts, cadence masks, hit boxes and movement rows. Packed grid storage has eleven bytes per row, high nibble first. The command handler words match the stack-biased loop at EED9. Sound reads include the preceding branch operand at FB3B and opcode at FC49. The alternate decay entries use five and four shifts. [Uncertainties](../commentary/uncertainties.md) describe optional entries and the conditional capacity exit. No new structural questions or lead IDs. The local analysis/annotate1.py script and its notes describe this one-time transformation from the frozen baseline. Do not replay over later source edits.

## Round 1 redirect

[Static flow and audio timing, command producers, two-player capacity samples and negative results](redirect/r1-a/handoff.md). Zero residual bytes, no structural changes. Uninterrupted tune bounds available for editorial review.

## Redirect 1b

[Map evidence correction](redirect/r1-b/handoff.md) confirms five versus four shifts, and locates the ResetSound call at EndSession. Return audio-map-01 to disassembly.

## Round 2 disassembly, pass-002

Verified [audio-map-01](leads.json) against pass-001 and immutable PRG with [one-time correction script](audio2.py). Physical intervals include header. Static confidence 0.95, fixed NROM [0,1,0,1], upper addresses alias $4000 lower.

- [14860,14862) and [14862,14890) share subtraction. TYA plus five shifts in total, STA $01, TYA, SEC, SBC $01, RTS give 248 at Y=255. $FB51 initializes $F6 to 255, $FB5A loads Y and $FB6B supplies A=Y to the four-shift entry via $FB6C, giving 240 for that test input before $FB6F writes back. The earlier denominators predict 240 and 224. No JSR found to the prefix in either mirror. $FA09..19 uses the packed duration bits plus $068D to index $F94A.
- [14741,14759) zeroes $F0..FF and $0680..06FF with descending signed loops. Sole direct JSR across both aliases at $D3BA, reached by $D092 and $D37B exit paths per [static listing](static1.txt). No independent startup call established.
- [16009,16292) matches the [timed reads](redirect/r1-a/check.log) and [loop analysis](redirect/r1-a/handoff.md). Header-selected uninterrupted playback stops at ticks 126, 45, 0 and 1008 respectively. Read spans constrain consumption only. Selection of $FF8F..90 remains unresolved. Adjacent directory and trailing FF run remain consistent.
- [Verified](pass-002-verification.json) with no new bytes. Header, PRG0, PRG1 and CHR classified/unknown counts are 16/0, 8192/0, 8192/0 and 8192/0. Reuse [routes](scenarios.json) including wave wrap and Game Over. No evidence for a distinct ending. No further attempts warranted without new conflicting accesses or caller evidence. [Handoff](progress.md#round-2-disassembly-handoff).
