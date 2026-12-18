# Redirect r1-a: plan, experiments and results

Input: checkpoint pass-002, commentary round 1. Unknown complement: empty (262160 of 262160 bytes classified), so no residual ledger is needed.
Protected files did not change (protected-before.sha256). The emulator server ran without a store, so analysis/state.json was never opened.

Terms: "natural" means reached with button input only. "Patched" means RAM was edited first; it shows how the code behaves, not that play reaches it.
Scripts are in tools/, outputs in logs/, pictures in screens/. E1, E8-E10, E12-E14 start from a snapshot of a running match.

| Id | Question | Method | Result |
|---|---|---|---|
| scan | Routines hidden in data, data hidden in code | tools/hidden.py scores every official-opcode run ending in RTS, RTI or JMP inside all PRG data regions by its operands, call and branch targets | The two known fragments and no other. Next best hits (04:85A0 and following) are volume envelope steps. 18 of 23,989 mapped instructions look odd: all are SEI, CLI, TXS or RTI in valid places |
| E1 | R1-L01 | Patched state (free-look views); data reads joined to instruction fetches by cycle | 8300-86FF read by the overview streamer, 8001-83C0 by the pitch column streamer |
| E2 | Name-table page | Patched packet in each VRAM queue, then physical VRAM read | KeepPage 0 lands in page 0; KeepPage $80 and the priority packet land in page 1 |
| E3, E4 | Boot codes | Natural, pads held from power-on | Both codes work; the pad 1 mask must match exactly |
| E6 | Warm reset | Patched: PC set to the reset vector target $FC6F | $0617, options and player cards survive. emulator.reset clears RAM and is a power cycle |
| E5 | R1-L04 | Patched score and clock in each half; menus by buttons | Group end, four knockout rounds and the trophy ending, all transitions by the game. 17 bracket writes |
| E11 | Group with index 2 | Patched CupGroup, group teams and Team1 | 18 bracket writes |
| E7 | Two-player modes | Natural from power-on | Both modes reach play; natural overview at the kickoff |
| E8 | R1-L05, CHR pages | Patched PlayerAction | Page sequence of ten actions, with pictures |
| E9 | Slips | Patched | Part d (LeaveResultScreen) is valid. Parts a, b, c and e were poorly designed (no lineups, wrong speed, end state only) and are replaced by E12 and E14 |
| E10 | Zone code $05 in the 4-3-3 table | Patched ball and holder | Stray targets outside the pitch |
| E12 | Dismissal, FaceBall, confetti | Patched from a natural match; writes and fetches traced | See below. Part b (parry) hit the hold path and is replaced by E14 |
| E13 | Effect of $0617 | Patched flag, holder and ball | Random gates are skipped |
| E15 | Which records are forwards and defenders | Saved natural matches, no patch | Records 0-2 and 11-13 line 3 (forwards), 3-5 and 14-16 line 2 (midfield), 6-9 and 17-20 line 1 (defenders), in 4-3-3 |
| E16 | Lost final; drawn final | Patched score and clock in each half, buttons for menus | Loss: round goes 3, 4, 3, the password screen asks TRY AGAIN; YES replays the final. Draw: shoot-out |
| E17 | Answer NO; knockout password | NO by buttons. The 24 glyph values written at $A8, then buttons | NO gives GAME OVER. The password of the lost final restores round 3, opponent and bracket |
| E17c, E18 | Finish the shoot-out with buttons | A for own kicks, A or directions for the goalkeeper | Not finished: every kick of both sides scored (15-15 and 7-7) when the step or time limit came |
| E19 | End of the shoot-out | Score bytes patched to 4-0 after one pair of kicks | Shoot-out 8-4, win screen, trophy ending |
| E14 | KeeperParries | Patched ball and ratings | Compared value is always 5 |

## Bank 2, $8000-$86FF (R1-L01, resolved)

- $8000: the bank's own number (2), like the first byte of banks 0, 4, 6, 8, 10 and 12. Static; no read was seen.
- $8001-$83C0: 30 x 32 pitch screen, row 3, column 5 of PitchScreenPointers. E1: 0E:CC10 read 193 addresses from $8100 to $83C0 with the camera at the
  bottom of the map crossing X $0500. The pointer and the 960-byte size give the other bytes.
- $8300-$86FF: upper-left page of the overview. $8300, $8700, $8B00 and $8F00 form a 2 x 2 grid; QueueOverviewColumn goes back $0800 and QueueOverviewRow $0400 for
  the second half of a packet. E1: 0E:CE2B and 0E:CEBD read it. $8300-$83C0 belongs to both screens.

## Unreferenced fragments

- 09:ABE4-ABF6 (19 bytes): the table before it has exactly four 4-byte rows, because X is built from two option bits (0, 4, 8, 12). The code
  stores constants in the same four attribute cells as the routine at 09:ABAE and ends in RTS; 09:ABF7 is a pointer table.
- 0A:916A-916E (5 bytes): the table before it has exactly eight 4-byte rows, because X is the facing (0 to 7) times 4. The code clears $A0, the same
  statement that opens ClearanceKick at 0A:90DB. 0A:916F is known code.
- No pointer, immediate pair, call or branch leads to either. Reachability stays open; the structure does not depend on it.

## Unreferenced code (R1-L02)

logs/l02-indirect.txt: the only indirect jumps are $E234 (IRQ table), $E724 and $EC82 (inline tables) and $E914 (far calls). No RTS dispatch. Every address
match for a caller-less entry is a coincidence inside other instructions or data, a reference from another caller-less routine, or the bank 4 far-call table entry for 04:9C97.

## Slips in the game

1. FaceBall: both DOWN_LEFT loads (0A:9FD5 and 0A:9FED) are unreachable. They follow dy < dx and then test dy/4 >= dx. An exhaustive model gives six facings, never the lower diagonals.
   E12: 66 calls, neither load fetched; the lower-right test ran 6 times, the lower-left one not at all.
2. LeaveResultScreen: E9 saw 5 (the minutes) written to $55; it stays after the change to the title, with $F8 = 0, so no IRQ uses it there.
3. BounceBall: static. A is always 0 at 0A:8B09, so the branch never goes.
4. Trophy confetti: E12 shows that only records 0-7 are initialised. Records 8-15 keep old RAM until their timers expire.
5. QueueCountryCode and InitMenu_TeamSelect: static, as described.
6. New, KeeperParries 0B:A791: LDA $EB1F instead of JSR. It reads the opcode of Random9 ($A5), so the value is always 5. Skill 6 or more always
   gives the straight rebound for balls below height 50, skill 5 or less always pushes aside (E14: 8 of 8 cases, A = 5 at the compare).
7. New, ReplaceDismissedA/B: the second search tests the card of X instead of Y (00:850B and 00:8542), so it always runs to its end. A dismissed
   computer defender is exchanged with record 2 (side A) or 13 (side B), a forward in 4-3-3, not with a midfielder (E12: offenders 7, 9, 18, 19, 20).
   Records 0-2 and 11-13 are the front positions and 6-9 and 17-20 the back ones; dismissed forwards do get a midfielder (E12: 1, 11, 12).
8. New, Formation433_Zones: records 16-18 and 32-34 hold $05 for position 5, the only codes outside $10-$EF in the four tables. With the ball in zones
   $30-$32 or $40-$42 the player gets a target far off the map (E10: $D330,$72A6); mirrored, player 3 gets zone $F5 and target $A458,$4465.

## Other findings

- Super Cup overflow: slots 17 and 18 are $05FB and $05FC. No located code uses them. The extra teams, always the last ones picked, are lost before the shuffle.
- The fourth PlayerStats byte is 0 for all 360 players: filler.
- 0C:87AF holds the numbers 0 to 15 in order. No reader was found.
- $0617 = $80 skips the random gates before a computer pass (A: 1 frame in 16, B: 1 in 8) and before a header (1 in 16). The tackle gate does not test it.
  E13, three seeds: the opponent test before a pass ran in 1 of 14 traced frames with flag 0 and in 14 of 14 with $80; the header gate said yes in 1 of 9,
  1 of 14 and 1 of 14 tests with flag 0 and in 9 of 9 each time with $80. ComputerPassA itself was not reached in these frames.
- Match type 3 (demonstration match): no located code selects it, so it was not run.
