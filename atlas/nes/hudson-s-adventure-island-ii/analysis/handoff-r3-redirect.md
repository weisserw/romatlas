# Handoff: round 3 redirect (r3-acceptance)

ROM classification: unchanged, 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Proposed byte, boundary or label changes: none.

Input: generated/pass-003 and commentary/source. Evidence: [redirect/r3-acceptance/notes.md](redirect/r3-acceptance/notes.md).

## Recommendation

Accept the classification and the commentary as complete. Apply four small comment corrections ([corrections.json](redirect/r3-acceptance/corrections.json), lead L15)
in the final editorial pass, rebuild, compare bytes and run the audit. No further disassembly or redirect round is needed.

| Id | Place | Correction |
|---|---|---|
| E01 | F:E58A ResetPpuAddress | Wrong fact: it addresses $0F00, not the palette, and then 0 |
| E02 | AlignToSlope | The scroll amount is added without its sign |
| E03 | JumpUpdate_button_down | The short hop also follows contact with an obstacle |
| E04 | ScriptOp_GotoUnlessLeftOf | The side left of the view is not tested |

## Error rate

0 of 60 fresh routines had a material error (95% upper limit about 5%); three had a minor one. Together with r2-review: 1 of 132 (0.8%).
About 110 further routines with numbers in their comments and 53 stage handlers gave only E01.

## Rejection review

| Claim | Evidence and what it rules out | Strongest other reading | Why it stops |
|---|---|---|---|
| 43E7 is a checksum of this PRG | Plain sum 98C3. The CHR checksum and the header check sum are right, so the convention is known | PRG changed after the sum was made | Needs another revision of the game; no effect on classification |
| A natural route to the debug menu exists | All stores to the state bytes and DebugReturn decoded: every route needs a value that only the menu sets, or an uncalled entry. Rules out a route in located code | Route removed before release | No further writer to look for |
| The 12 unread blocks have a reader | No operand, pointer word or split pointer. Does not prove they are unused | Leftovers of the original data tools | Data role rests on bytes and neighbours, not on a reader |
| Uncalled routines are data | Complete code with valid successors; no reference. Reachability stays open | Library and test leftovers | Code role is supported |
| Ids 28, 2E, 38 can be identified | Pictures and motion known | Parts of the inside of a creature | Needs a manual or the authors |
| Flag $20 has a meaning | Never set by a located store, only cleared | Spare bit | Nothing left to read |

## Progression

Hidden eggs to both bonus areas, the item room and the warp room, the egg pick with the island walk, and CONTINUE with the bees now run as connected transitions (scenarios.json).
Still open is complete natural play of the later stages; it is slow by input and no question depends on it.

## Limits

Most routines outside the samples have had no second independent reader, so by the sample perhaps 1 in 100 still has a material error. Finding these is editing, not research.
No toolkit issues found. scratch/ was not cleaned.
