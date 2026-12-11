# Round008 independent disassembly review

Fresh configured-binary decode independently checked 497 exact ROM bytes, 246 candidate and 19177 existing starts, all direct targets and incoming operand boundaries; zero conflicts. Primary evidence: instruction-audit.json, independent-primary.json and callee-primary.json. Legal decoding alone was not used: each local contract combines established RAM fields/services, meaningful transformations, exact control joins and bank/stack requirements. All proposed physical bytes were previously unknown. Static provenance only; no natural selection or executed-fetch claim.

## Material corrections and conditional contracts
C00B at physical1C01B loads Y from BF and restores mapper from C000,Y, preserving A through PHA/PLA; it does not restore BC. BF6 is required for the bank6 continuation witnesses at DD2C and DE31. C104 saves incoming A in BC and Y in BD, pushes old BF, selects6, then C030 dispatches ordinal4 and restores BF4 before bank4 B38E. Thus BC6 in prior proposal prose was an incorrect shadow name, not evidence against the local role.
DE31 starts ADC1 without loading04: it stores incoming A+1+C in04, then old05+carry in05. The pointer-increment witness requires incoming A=old04=84A3 low A3, Cclear, bank5 mapped and BF6. Header84A4 has accepted4 grammar. DDB8 adds4 plus incoming carry, not unconditionally4; witness uses Cclear.
19C1D step!=2 branches to local RTS; equality clears actor identity and TSX/INX/INX/TXS discards one return frame. Two nested return frames required for that escape; stack depth is a stated contract, not proof of actual entry. CCE4 requires Y selecting partner state and one saved response byte above valid return; state14/15 replaces this byte, other states restore it, then CB51 changes06/07 to08/09 before header/stream operations. Identity38/state0/savedA5 supplies a finite ordinary-return witness, not universal CB51 return.
193A6 has accepted predecessor fallthrough. Full grid loop LSR at19420 and matched PHA19423/PLA1942D terminates after finite halvings; no unmatched caller-data premise applies to normal entry. Direct941A entry still needs saved counter. D216/17 NOPs have explicit branch targets and converge on established C753=JMPE780. No claim that C753 is A234 or always returns.
C104 ordinal4 table cell physical1802E encodesAA27; finite helper doubles incoming A, addsAA44, writes pointed actor fields20/21. B364 balances two saved bytes; B38E clears exactly03C8..03D7 and returns. Secondary133F1 contract selects1/resetcounter and joins existingRTS, preserving unsupported133EFprefix and prior primary layout. Accepted C0EF/B4FC secondary explanations remain unchanged.

## Per-span role assessment
- Physical1D96E..1D978: Increment actor step14 modulo256 and return; valid writable06/07 actor pointer; preceding selector path/trailingTAX excluded.
- Physical1DD2C..1DD58: Double scratch04/05 into actor3A/3B,set36=1,selectbank5/motionAD29,restoreBFshadow throughC00B,join acceptedmotionstore/stepadvance; valid actor andBF6.
- Physical193A6..193B8: Accepted predecessor fallthrough advances parameter-grid row04 when20>=46 and04!=4,then accepted signed-count/grid consumer; localhalvingloop941A has matchedPHA/PLA.
- Physical1DDB8..1DDBD: Add4+incomingcarry to supplied index and join accepted bank5 pointer-group resolution; finite identity38/header4 witness A16hex,Cclear,04/05=0020,BF6.
- Physical19C00..19C12: Conditional progression/input18update,clear03D9/03DAandRTS; precedingRAMcall excluded.
- Physical19C1D..19C30: Actorstep14!=2 returns locally; equality clearsactoridentity and explicitly discards one returnframe beforeRTS. Matchingpath requires two nested frames; no ordinaryreturn claim.
- Physical1CCE4..1CCF6: Partner state14/15 overrides savedresponseA, otherwise restores savedA,tailCB51. One savedresponsebyte above validreturn; OtherPtridentity38/state0,savedA5 witness acceptedheader5.
- Physical1C8D3..1C8E4: Conditional acceptedcountdown/response continuation or sound4andacceptedCA11; leadingNOPexcluded.
- Physical1D1D1..1D1FE: Result/state comparisons follow accepted gate call; exact joins accepted setup/return or newlytargetedNOPjoin; fullselector/naturalentry unclaimed.
- Physical1D20A..1D216: CompareScratch00with82/81andjoin acceptedsetup or specifically branchedNOPjoin.
- Physical1D216..1D224: Two specifically branched-toNOPs then conditional06CAclear/C753service/acceptedRTS; C753=fixedJMPE780, notA234.
- Physical1D3C1..1D3D7: Signed/unsignedmargin and scratch predicates join accepted animation/setup continuations; independently closed subentries.
- Physical1D8A5..1D8B8: Two margin/flag entry predicates terminate localRTS or acceptedturn-recordload; no claims about naturalentry.
- Physical175A5..175AF: Add scratch00 to incomingA+carry,storelow04; add scratch01+carryto05; existingcommandtransition follows. Initial74excluded.
- Physical1771E..1772A: Storeincomingcoordinate low0720,adjusthigh0721byFF+carry,RTS; suppliedcarry is borrow state.
- Physical183EB..183F9: Selectsound32/39from32==80,submitC5A2thenacceptedslotreset.
- Physical19671..19677: Set side resource29to10 then acceptedidentity38header4initialization.
- Physical196E0..196E9: Conditionally increment73/requestFFstop or acceptedstatecountdown.
- Physical1989B..198AB: Actorfield34selects preserved sound or transformsScratch01by-36+2C before accepted soundrequest.
- Physical19B71..19B76: ClearD0andRTS; precedingC054call excluded.
- Physical186A4..186AA: Copy18to03DAandRTS; earlierRAM-JSR/mixedprefix excluded.
- Physical1DC9E..1DCA6: Cap supplied coordinate atC8into04 thenacceptedtargetclampcontinuation.
- Physical1DE31..1DE3D: Store incoming A+1+carry to04, propagate carry into05, setY7 and join accepted header copy. Pointer increment witness additionally requires incomingA=old04=A3, old05=84, Cclear, bank5mapped, BF6 restore; header84A4=4.
- Physical1C76D..1C774: LoadOtherPtrfield2E and tail acceptedE5EAaction-highbitservice; trailingNOPexcluded.
- Physical1D143..1D149: Conditionaljoin acceptedstep/delaysetter or acceptedC753service/RTS; predecessorA234fallthrough structuralcontext.
- Physical1E53F..1E55D: Conditionalstream/actor17helper and bank6actiontail; identity38header5 ordinary88recordwitness, not universalDE88return.
- Physical1C80D..1C828: Initialize0618/061C/0619/061AfromincomingA/B0/actor2-20/actor3,passactor4toacceptedactionremap; leadingNOPexcluded.
- Physical17388..17391: Increment suppliedactorfieldY,branchacceptedcommandcountdown/flagservice; initial27excluded.
- Physical17394..17399: Requestsound1thenacceptedcommandcountdown.
- Physical18338..18345: Testprimaryactorstate7,clearcombatflagbit0andjoinacceptedactorend scan.
- Physical13693..13699: A1A/C104 withBE0/BF4 selectsbank6ordinal4AA27; finitepointercopyAA78→OtherPtr20/21,ordinaryreturn.
- Physical17AD8..17AE1: Phase61=0Ejoinsacceptedendingroute;otherwiseacceptedtimer/phaseincrement.
- Physical1E23B..1E247: Store05,loadside36into02,callacceptedE050facing/displacementservice,RTS; leadingBRKexcluded.
- Physical133F1..133F9: Selectedpointer1/C104 thenfiniteB38Eclear03C8..03D7andacceptedRTS; independently meaningfulsecondaryentry,primary133EFprefixexcluded.
- Physical13DD7..13DDD: SaveOther20/21to32/33throughbalancedB364,then secondaryB3E1pointerselect1/resetcountertail; BE0/BF4,validOtherPtr.

## Scope and continuation
All 35 coherent spans supported, including connected fixed and secondary paths; no artificial lead ceiling. Excluded seams remain materially ambiguous: BC40 indirect-read/BRK/reset chain lacks independent reset role, B2E5 retains table/native alternatives, PLP has no independent saved-status/field constraint, opcode4 bank5 reader relationship unresolved. Bounded primary current-reference/consumer inspection does not justify generic Data for these mixed bytes. These reasons and exact residuals remain in r7 deferred-avenues.md, not terminal exhaustion.
No unchanged gameplay replay: milestones7/13 and both terminal screens visited,3/17 player initialization negative; new helpers give no credible new initializer method. Execution coverage unchanged. All existing annotations and history preserved. Full current-source commentary required after acceptance; final editorial pending.
