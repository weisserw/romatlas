# Redirect 2 • pass-002 • incomplete

[Plan](plan.md), [ledger](ledger.json), [reproducible checks](check.py), [primary results](result.txt), [input verification](../../pass-002-verification.json). Unchanged internal complement of 13 bytes across ten half-open physical intervals. R2-01 proposes eight bytes in seven parts as Static generic Data for independent disassembly review. Zero accepted in redirect. Five bytes withheld. No reachability change. [Earlier decisions](../../progress.md), [prior tests](../../r2/audit.py), [source](../../../commentary/source/game.asm). Context in ledger is the local MMC1 view, fixed upper 14/15 with unknown low slots on upper-only claims.

The revised inference concerns bytes surviving between **independently bounded** objects in this image. An orphaned operand or cut opcode can have program ancestry without constituting any instruction here. For each proposal all candidate starts inside its interval consume bytes of an independently established neighbor, with no supported overlapping entry. Left boundaries exclude a preceding operand carrier. This requires meaningful adjacent structure on both sides. Mere failed decoding, missing callers or exporter behavior would be insufficient. The neighboring structured data and interrupted program interpretations sometimes compete over origin but both support a noninstruction byte in this image. Do not imply that these are intentional constants, recreate a missing opcode or alter the bordering source.

[Results](result.txt) cover all 14801 instruction starts for direct operands, relative targets and paired immediates within 16 bytes, including target minus one for return tricks at the ten seam starts. Word matches are candidates only. At 1BF2A the apparent BF3E is patternSource in the bank 12/13 code near PatternFields, not a stacked return in bank 0/1. 1EFC8 is AND, across a return from the 3F load. The six indirect JMPs use placement words, motion words, an eight-byte inline skip, two direct word dispatch schemes and audio words (source lines 2921, 5056, 20122, 22675, 22737, 23998). None introduces a seam handler. No claim to exclude arbitrary computed targets. No unreviewed classified source in [commentary](../../../commentary/progress.md).

## 03f4f

Propose 03F4F. [Rows and homologs](result.txt#L125) versus [mask code](../../../commentary/source/game.asm#L1525). The first fifteen rows all yield 16 cells. Counting 16 independently in the last ends immediately before 56. Three sibling bodies predict the exact preceding byte from the LDX register operand and test the corresponding array, latch and cue before RTS. The matched 25-byte tail starts with A6 56. A new LSR would absorb its opcode. The actual 03 at the left belongs to the final run. Strong operand residue, no intact INC claim.

## 03ffa

Split 03FFA–03FFD. [Bank endings](result.txt#L72) and [replica](../../../commentary/source/game.asm#L1632). The FF-terminated mask ends exactly before A0 1F A9. Across all seven low pairs only the suffix beginning at FFED repeats consistently, with ED FF vectors. Fixed NMI FFEA maps to 1FFFA, a JMP, in its own context. The one classified LDY #1F at 17C70 copies 32 bytes via indirect load, without the A9 continuation. No corresponding setup contract. **Hold 03FFA–03FFC** because LDY fits entirely, plausibly an interrupted setup, yet two trailing literals also fit. Propose 03FFC only. A9 must consume SEI and immediately lose A to LDA #FF. Starting at 1F also consumes SEI. Whether the first two bytes are literals or LDY, the third survives outside any supported instruction. No reset alias through this prefix established.

## 07934

Propose 07934. [Row check](result.txt#L126) independently predicts 32 cells from fifteen rows. Last row ends before 83. A run 83 20 would double its width and absorb JSR. SAX would also absorb JSR. [TimedInputTail](../../../commentary/source/game.asm#L1943) saves the result, restores via 06FD after refresh and jumps to B908 inside overwritten rows. At [11818](../../../commentary/source/game.asm#L11818) and 12090 coordinateYHi 83 completes coordinate staging before range checks and D38F/D3C2. These have intervening instructions. No exact immediate predecessor match. Isolated residue or extra literal both credible, no specific STA claim.

## 07f5c

Propose 07F5C–07F5E. [Palette bound](../../r2/audit.py#L10), [all D38F occurrences](result.txt#L87), [scroll](../../../commentary/source/game.asm#L2051). The last of 21 referenced 16-byte sets ends with 30. The next pair lacks the 0F quad opener. Five other word instances all have JSR prefixes. BF93 uses mode 88 and displacement 82, compatible with coordinate work, but lacks the D3C2 pairing. It ignores incoming A and does not establish a call. SAX and DCP both consume the BF93 call opcode. D38F in the fixed image now lies inside a map routine. No intact transfer, historical opcode uncertain.

## 0ada1

Hold 0ADA1. [List lengths](../../r2/audit.py#L14), [last bytes](result.txt#L5), [carry path](../../../commentary/source/game.asm#L2562). All 51 list starts consume 4n+1 through FF, no recurrent 60 trailer. The apparent AD91 at 050CE straddles 9198 and 91AD map words in another pair. The carry branch targets AND immediately after 60 and JMP rejoins the store before the saved Y is restored. This excludes a return on that branch. A standalone RTS before the carry block fits completely, as does a spare literal. Neither has another discriminating contract.

## 0ae0f

Propose 0AE0F. [Anchor](../../../commentary/source/game.asm#L2628), [format](../../r2/audit.py#L16). Three successive immediate loads with intervening stores to 20 and 21 predict a store-shaped next byte. Compare paired sprites at 3270–3318, though 58 does not identify an attribute. 85 lies outside the eight-aligned pairs. STA 70 would take the first of 17 pairs matching 17 grid pointers and fall into JSR 5088 with saved Y outstanding. Coordinate byte 70 also begins a repeated coordinate pattern. Supports cut byte, no destination claim.

## 0b0b1

Propose 0B0B1. [All instances](result.txt#L94), [consumer](../../../commentary/source/game.asm#L2766). Nibble products and two bytes per cell end the final grid at the preceding zero attribute. Six intact calls match 85 8E before JSR B15E. That callee actually consumes 8E four times in offsets 0,1,3,2. Five comparisons also repeat the B270 call. STX would swallow two bytes of B15E's call. Strong operand remnant without requiring a lost STA.

## 0b20f

Propose 0B20F. [SaveGridOrigin](../../../commentary/source/game.asm#L2826) matches StampFourCells in four ordered saves and alignment before changing destinations and saving two flags. Neither final load/push has a second exact instance [here](result.txt#L102). No particular continuation recovered. [ExpandCell](../../../commentary/source/game.asm#L16164) directly selects the B200 word base with doubled area. A9 would take its first low byte then encounter unofficial B3 EE, with six saves still outstanding. The independent table origin and end of a complete PHA isolate the byte even though no intact sequence predicts its immediate value.

## 1c1ae

Hold 1C1AE. [Dispatch table](../../../commentary/source/game.asm#L13554), [triple return](result.txt#L80), [word and split checks](result.txt#L29). Selector 0A enters C17A and both outcomes already return. 0B enters C19F exactly via JMP, with no minus-one bias. C19E and C19D words at 093C4/6 lie in C19F,C19E,C19D,C19C descending data. Triple 60 is unique in PRG. Its two ends are supported code, so repetition alone cannot establish spare data. An extra no-op handler is plausible but no distinct contract separates the middle RTS from a spacer.

## 1f71c

Hold 1F71C. [Vectors](result.txt#L137), [local code](../../../commentary/source/game.asm#L22596), [parallel bytes](result.txt#L122). IRQ maps to FFE9, switchable replicas point to FFED. No F70C or F70B word or split setup. EnableNmi returns normally and its parallel body has TYA/PHA after RTS. The 29-byte WaitFrame match begins after the disputed byte and follows a different RTS in the copy. Thus neither duplication extends the boundary. A spare RTI stub would require an interrupt frame, unlike ordinary helpers. No distinguishing entry convention or repeated data pattern.

## Frontier

Return R2-01 to independent disassembly. Altered RAM or synthetic entries cannot distinguish past cut instructions from spare literals. [Progression](../../scenarios.json) includes remote area, bosses, defeat, victory and epilogue through the final repeating loop, superseding the broken illustration shortcut. No distinct unvisited terminal transition identified. Further routine battles do not test these boundaries. No fresh execution claim or fidelity check required by these read-only tests. [Toolkit](../../toolkit-issues.md) — no toolkit issues found.
