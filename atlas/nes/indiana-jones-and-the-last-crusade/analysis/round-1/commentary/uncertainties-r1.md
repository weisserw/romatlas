# Redirect questions from round one

All ranges hexadecimal physical, end exclusive. For low page i use slots [2i,2i+1,30,31], fixed entries [null,null,30,31]. Compare analysis/investigation.md and source/game.asm by physical comment.

* Is 3FC49–3FC62 part of the delay? Compare the two possible operand alignments backward from the supported entry at CPU $FC52. Check the last immediate and fall-through, equivalence to the other split wait paths and any indexed/vector entries into the prefix. A jump over the run does not settle its role.
* Are the two single $EA bytes at 1D28A and 1D297 parallel timing prefixes? Compare both adjoining routines, branch landing positions and cycles. Check for indexed calls at offsets from the adjacent paths.
* Is EEA8–EEAA an inline argument, slack or BPL +0? Check displaced saved return PCs and handler records around the preceding jump in page 3.
* Check for late-bound null callbacks before dismissing the $60 and $40 holes in coverage1.txt. Compare entries at $8000 and the same jump slot across pages, vector changes via $07FE/F and RTS targets with bias. A spare return by itself cannot decide the boundary.

## R1 frame hook candidate

At E1C1, E1D2 and E1E3 each initializer writes $A1B0 into $0654/$0655,X before the selector at $0656,X. This is physical E1C0 (RTS) in [6,7,30,31]. The next initializer overwrites that value before the first yield. A bounded comparison of 113 writes of $0654,X in CE07–F344 gives 20 distinct addresses. The other 19 are instruction starts, including 45 references to a bare RTS at D30F. Compare the frame hook contract at CB99, consider the overwritten installations against the null callback layout and test whether a disabled hook still establishes intended code role. Ordinary reachability is a separate question.
