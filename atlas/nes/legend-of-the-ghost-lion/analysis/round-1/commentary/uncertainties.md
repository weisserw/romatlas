# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 001 questions for redirect
* C1. ListCursor at $CC5D consumes three consecutive bytes. Compare the inline addresses in PickCommand, PickGoods, ChoosePricedItem and BuyTravel to physical 182F6, 1836D, 19289 and 19405. Resolve the last six bytes against the fare table indexed at $93F8. Look for similar isolated triples by AskYesNo and pointer graphics by BlinkCursor.
* C2. Check physical 1906F and 196C4 together against the grid selector. Grid mode one has a fifth row and a different caption. Test whether the command submenu and larger list form a closed path through the gap.
* C3. Physical 1CD28 and 1CD7A both start with a call into 1CDDE. Compare the callee's palette window with FullRange and SpriteRange, including the exact return paths. Compare 1F139 with QueueImage and 1F49E with FillAttributes.
* C4. Check physical 1ED67 and 1EFF2 against WaitFrame and LoadScroll. A separate scroll pair is selected by immediate X=4 in repeated prologues within ScrollRight, ScrollLeft, ScrollUp and ScrollDown. Test these as alternate entries without asserting use.
* C5. Check 1B2D7 for the end of uniform padding and the start of coherent records or program fragments. Revisit the longer mixed gaps identified in the disassembly handoff with independent local bank contexts.
