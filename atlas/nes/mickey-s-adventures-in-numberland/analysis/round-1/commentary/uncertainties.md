# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 structural questions for redirect

Physical bounds are half open. See source/game.asm by label and analysis/d1/gaps.json for ends. No structural changes made here.

* Bank 9 SetUpChoices reads C2B9,Y (122c9..122ce), DrawProblemRow reads C3D6,X masked to four entries (123e6..123ea). Check the five allowed layout values and the four symbol values against the drawing code. RefreshBankedDisplay calls C4B3 in the puzzle route, inspect 124c3..12543 and its queue producer at 13a20.
* Bank 11 ChooseDifficulty reads C949,X for three possible rows, CreateMapActors consumes triples at CCC1,X with up to four actors. Check 16959 and 16cd1. DispatchMapDisplay uses CDF7,Y with the current label state, inspect the handler table and the writes of states one and three before resolving 16d20. Bank 12 RevealTerm doubles the index below three for DE79,X, check 19e89. Bank 13 AskTwoChoices indexes D6D1 with zero or one at 1b6e1.
* Fixed bank 14 PrepareStageColors takes four bytes from 8957 at 1c967 and AssignSpritePatterns uses 99E1 at 1d9f1 for four tile offsets. Confirm domain and alignment. MapLevelHeader reads level pointer and maps the target, check the 17 byte copy just after it at 1c142 against map variables. EnterStageDisplay and MapStagePatterns have unresolved mapper continuations too.
* Fixed bank 15 PlaySample sets NMI to FF6A (1ff7a). Check save/restore and RTI. Actor scripts call words through EnterCallback, check the inline words and stream boundaries for the late motion routines and text signals. In bank 13 BeginClosingMessage maps bank six into A000 through MapMiddleBank, check C000 continuity into 1ac94 and look for the text pointer D012. Bank 7 MapScreenSource maps by descriptor, test which slot changes before resolving the short copy paths.

The DAC loops and packet directory support sample storage but exact extents per sample and audible identities remain uncertain. CHR includes PPU readback payloads as well as patterns. Map and actor data use banked pointers and shared buffers, so names describe a particular use and do not imply exclusive ownership. Retained generic spans follow the d1 pattern and reference checks plus the indexed consumers in this listing. Several gameplay state names describe only their visible mechanical transitions.
