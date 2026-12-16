# Round007 disassembly handoff

## Round007 disassembly complete — incomplete ROM

ROM classification: 99.24% (130089 / 131088 bytes classified; 999 bytes unknown).

| Physical8KiBbank | Code | Data | Unknown |
|---:|---:|---:|---:|
| 0 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 |
| 2 | 0 | 8192 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 0 | 8192 | 0 |
| 5 | 0 | 8192 | 0 |
| 6 | 3561 | 4617 | 14 |
| 7 | 526 | 7650 | 16 |
| 8 | 7133 | 1053 | 6 |
| 9 | 3692 | 4382 | 118 |
| 10 | 475 | 7715 | 2 |
| 11 | 2335 | 5750 | 107 |
| 12 | 7702 | 281 | 209 |
| 13 | 3898 | 4262 | 32 |
| 14 | 7018 | 764 | 410 |
| 15 | 2733 | 5374 | 85 |

Header16Data separately.39073Code+91016Data;924gain=884Code+40Data;39newannotations,all3032regions have evidence and allpriorregions unchanged. ThreeR6leads verified. Fresh448new/18729existing instructionstarts and40Data bytes independently reviewed;0conflicts. Static only; no new fetches/naturalreachability. [Independent review](../round-007/independent-review.md), [audit](../round-007/instruction-audit.json), [actual counts](../round-007/classification-report.json), [exact unknown complement](../round-007/unknown-complement.json).

39synchronousannotations/map.validate/save/export succeeded BEFORE freshcheckpoint round-007-disassembly, byte_identical=true. Map/stateSHA256 5a4d2f43af489330166353b5be21a54c3d8a190bd9738b6e35efa509645ade12; unchangedROM SHA256 3ff7f1d20d8e13c6d10b757c5b8d3edffb87d907e5ff0591b0806fd1d0f1c1c2. [Verification](../round-007-disassembly-verification.json). Full current-source commentary required next; prior readable source23f8a195dca206ae3d6fd1fdc12f00b029fa85a4a83de885899fddd9724da320 preserved, finaleditorialpending.

Important corrected semantics for commentary: A234with1B0/state0 stores40inScratch00 but returnsA0;196FDthenCMP40takes9713RTS onthatwitness, whileheader4suffix has independentidentity38 headercontract.19838CLC/SBC subtractsfield23plusone andstoresunindexed2A;1E617incrementsincomingAthenstoresfieldY, nofieldload;13777incrementscounterunlessalready3, not universalbelow3clamp.19D73/19D85require saved0426/7 validactorpointer becauseC056copies0420..042Fto00..0F. Inactive records skip subtraction; restoreworkspacebeforeactorY/flags. DB26selected3/field12bit0clear localreturn only.

No unchangedgameplay replay: artificial7/13andbothterminalsvisited;3/17negative routes preserved, no new justified playerinitializer method. Residual999need localizedredirect aftercommentary; exact deferred barriers preserved in [R6 frontier](../redirect/r6-20261211-localized-review/deferred-avenues.md). One substantialpass, notterminalexhaustion. Executioncoverage unchanged/separate; source readability newlyadded924bytes requires commentary. No toolkit issues found:0confirmedbugs,0suspectedbugs,0groundedmissingfeatures,no blocker;[toolkit report](../toolkit-issues.md). No toolkit/ROM/source edits, publishing, archive, deletion orcleanup; all evidence/state/assets local.
