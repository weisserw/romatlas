# Round 1 redirect • pass-001

[Plan](plan.md) • [Complement, references and controls](results.txt) • [Post-jump comparisons](control-results.txt) • [Schedule](schedule.txt) • [Source](../../../commentary/source/game.asm). All offsets hex inclusive, CPU pair n = [2n,2n+1,14,15], F = [unknown,unknown,14,15]. Fixed addresses do not require lower slots unless stated.

Reproduce on pass-001 only with PYTHONPATH=analysis/d1 python3 -c 'exec(open("analysis/redirect/r1/study.py").read());exec(open("analysis/redirect/r1/controls.py").read())' and python3 analysis/redirect/r1/schedule.py. State and map SHA-256 64bf4b1b40d5a2069929632b374207bf31edf2b81c60d357269b04f71f349212. 25,704 instructions decoded against internal boundaries. Results include raw word scans and conservative indexed candidates across slots, even fixed callers with no proven lower window. The first line of the controls output (1:B087) is in results.txt. No direct refs to gaps. Prior split, word and service dispatch resolution in [dispatch.py](../../d1/dispatch.py) and [graph.py](../../d1/graph.py) would have seeded any listed entry. Check literals as hypotheses only. 3:A062/A070 are repeating display records, 6:837E/8746/9788 are AD absolute loads, 2:A44B/A607 sit within roster records. No address-building consumer for these apparent words. No proposal changes reachability or the current map.

| File | Pair:CPU | Neighbor contracts (source line) | Decision |
|---|---|---|---|
| C0F4 | 3:80E4 | PromptRows / DrawMainScreen 7468 | open |
| C441 | 3:8431 | OpenBankedPanel / AdvanceBracket 7965 | R1-T |
| D879–D87A | 3:9869–986A | RestoreGameSide / GetScoreName 11147 | R1-S |
| 149D0 | 5:89C0 | TickActorFrame / CheckPrimaryButton 18035 | R1-T |
| 15F20 | 5:9F10 | RecoverActiveActor / RecoveryFrames 21271 | R1-T |
| 16236 | 5:A226 | DispatchBallState / BallStates 21724 | open |
| 187BC–187BD | 6:87AC–87AD | OpeningTargetPairs / RotateFacing 26384 | open |
| 1928F | 6:927F | ServiceCloseResponse / MoveToScriptPosition 28250 | R1-T |
| 1A119 | 6:A109 | RevealAnnouncement / HoldOrSkip 29984 | R1-T |
| 1E177 | F:E167 | WriteColumnAttribute / CameraThresholds 35429 | open |
| 1ED8F | F:ED7F | ShowFourthPairScene / SetMatchPatterns 37593 | R1-T |

## R1-S • high confidence static entry and data correction

Pair 3, valid JSR frame, $86/87 = B52F + 2*regular game, Y = side 0/1. LDA ($86),Y enters the observed ASL/TAX at 986B. The result indexes A34F/A350 to return an FF-ended name in $88/89. Compare 9808–9818 with the same indirect load, AND #3F, shift, same output and a different directory. B52F base follows 8495–84AF, +2 at A9F4, side loads at 85EB/8612. All 2,214 regular fields use only bit 7 and ID 0..26. ASL alone discards bit 7 and leaves even offsets 0..52, each appearing 41 times per side. All 27 words lead to exact names in results.txt, consumed via 9884/9899 negative stops. This joint domain, local duplicate and register contract distinguish the two bytes from an isolated pointer to 86B1 (mid-score formatting, needs accumulator setup, no pointer reader or array). ScheduleFilter 0..2 (10637–47) cannot extend 976A/976D masks here. Actual calls 86BD/86FC enter 986B with cached opponents. No executed entry at 9869 claimed.

Correct the misleading MenuTileData at line 14223. Full F53F–FE96 (B52F–BE86) is two fields per game. 9576 encodes total 04AC and regular limit 0453. Initialization at 10647 and comparisons AA02/8818, explicit doubling and next code BE87 independently fix bounds. Final 178 bytes starting FDE5 use IDs 27..33 and flag bit 7, corresponding to 89 paired slots AA54..AB05 and schedule abbreviations 1WC through NBAF at A430. Follow 11034–11096 for live participant substitution. These IDs would overrun the score directory. Limit the proposed 9869 contract to regular games. Preserve the existing data classification, update its evidence and label, and explain this distinction in commentary.

## R1-T • proposed isolated Static RTS bytes for independent review

Identify singleton holes without selecting by byte value. All five between accepted instructions across the entire map follow an absolute JMP and are exactly 60. They fall at different parities and alignments, across unrelated subsystems. Every other absolute JMP immediately followed by 60 in code has an independently targeted RTS there (41 controls). There is no common alignment rule or surrounding constant series. A sixth post-JMP singleton is independently bounded by a frame table. The repeated, position-specific convention and stack-compatible exits favor detached RTS instructions over six unrelated constants. This is weaker than R1-S. Treat as individual static return stubs only. There is no evidence of fallthrough, a specific caller, a code generator or historical deletion. A competing model is one-byte padding using RTS as a safe opcode. Do not infer a reachable path or require a return after every JMP. If review finds the population evidence insufficient, the controls only establish a pattern, never an actual edge.

* 8431 after 842E→8C16 rejoins 83BF via 8C24. The menu JMP dispatch through 841A/8420 selects 8426, with no local stack pushes left. 8374,X scan at 8308 could cross code for invalid save data. BF2C in pair one sets 04, in 02 03 04 08 0C, the same five choices bounded by 8350. No intended constant at index BD.
* 89C0 follows the frame helper's 89BD→9C29, which adjusts 0458,X and returns at 9C3F. Compare the local RTS at 89BC. 88D9/E9 are 16-entry frame planes with direction plus variant×8, not indices D7/E7. Direction wraps below eight at 8410, lookup at 8A91 skips negative entries.
* 9F10 has closest controls 85CF→8E6B and 8681→8E6B, both immediately followed by an RTS then indexed animation frames ORed into 0458 after masking F0. BNE exits at 85C0 and 8675 establish the peer RTS roles. 9F05 and 9F0D both tail to BFA8 with RTS at BFAD on lock. Here no bypass branch survives in the graph. 9F11 and 9F20 both use zero or unsigned right-shifted heights, cannot index backward. 60 would overwrite high flags. No indexed candidate reaches the singleton.
* 927F follows 927C→C711 service 03 through the bank-saving trampoline. The service returns to the original caller. 9238/9240 direction planes of eight are not indexed by 47/3F.
* A109 follows A106→C06F→C419. JSRs at lines 30043,30131 and the tail at 29962 support ordinary return context. SkipAnnouncement discards its own caller frame only within the separate wait path. A030 prefix X=41..0, A02D filter 0..2 and A0AA doubled announcement selectors 0..5 from period gates at 36260–96 and line 30134 exclude this byte.
* ED7F follows ED7C→AE51 under [8,9,14,15]. AE51 balances saved X, loops and jumps C04E. JSR callers at 36291 and 36461. The next wrapper selects pair zero. No indexed candidate. ED74 does not need a trailing return, so no universal wrapper rule.

## Remaining rejection review

* 80E4 after tiles. 7413–7468 supplies 80D0 and 80DA, mode 7 via CE71 planes to D1B4, inclusive X=9 and rows=0. Exactly ten bytes each, no terminator needed. 8017 indexes team IDs, not CD, and FA2B/FC7B read pair two. Excludes an extra displayed tile but cannot separate a spare tile or marker from detached RTS. No absolute tail or row-parallel marker.
* A226 follows JMP ($94). 28 low/high slots from A227/A243 end at A25E. Earlier A15C..A17C and A1F9/A201 use directional indices, not 25..CA. Same JMP ($94) at 9821 and A6FD goes straight to arrays. Unlike absolute tails, no matched post-indirect RTS control. A sentinel or extra constant versus isolated RTS remains ambiguous. Patching a selector cannot access index minus one.
* 87AC and 87AD separately. 873C CPY #2/BCC ensures Y=0,1 in both lock paths, giving four addresses 0195,0208,024E,0208. Neither 60 extends these planes. Two equal bytes may be additional constants or two stubs. Unlike long uniform data, this exact doublet is also verified code at 81F0, A2DD, B773 in pair five and 9C6D in pair six. Neither byte has a peer-specific role or supported return condition.
* E167 after RTS and before three low/high thresholds E168..E16D. All six absolute loads at 35467–35517 account for the latter. Quadrant masks E128 and shifts E12C indexed by row/scroll bits and palette cannot extend here. Paired RTS controls above each have a conditional skip over the first return. Column write ends with a loop and no comparable bypass. A spare threshold or alignment byte before E168 remains credible.

Generic data would erase the concrete code alternative in each open case. An arbitrary forced RTS demonstrates only stack mechanics. No unexplored supported selector, dispatch, task, screen stream or bank transition was found that discriminates these readings. Commentary's remaining DMC, art and presentation substructure questions lie inside already bounded non-code, with no gap overlap. No gain expected from further unrelated gameplay.

## Progression and editorial notes

[Replay](end.py) uses d1/routes.jsonl lines 4–15,85–89,102–106,111–192 without intervening branches. Reproduces clean save and register edits, checks operation states, reaches frame 3009. Then up to 14 blocks of released input 248+2 frames each with a fresh two-frame trace at the end. Stopped after eight. [Samples](samples.jsonl) are frame, banks, summary and switchable ROM fetch rows in d1 format. Detail dropped by design, aggregate drops zero. 69 distinct switchable starts, 15 previously observed and 54 static. Artificial scenario only. Pair six 9FDD greeting at 3259, pair three 84E0/8502 with pair zero emblem motion through 4759. [Staff](roll2.png) at 3759 and [later credits](roll4.png) at 4259, [menu](roll7.png) at 5009 under pair one. This covers the outstanding ending milestone. No new unknown fetch. No separate boss route identified.

Correct commentary for prompt width above. At 32660 StreamTileBytes increments Y then CPY/BCC, zero width sends one byte. At 8093 page XOR starts at 2, BEQ repeats on zero and exits at 2. Keep other mechanisms separate.
