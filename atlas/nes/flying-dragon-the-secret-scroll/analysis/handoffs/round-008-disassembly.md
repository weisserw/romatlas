# Round008 disassembly complete — incomplete ROM

ROM classification: 99.62% (130586 / 131088 bytes classified; 502 bytes unknown).

Accepted497StaticCodebytes/35spans;39570Code+91016Data. Independent246new/19177existingstartaudit:0issues. Allpriorregionsunchanged,3067evidence-backedregions. [Review](../round-008/independent-review.md),[freshprimary](../round-008/callee-primary.json),[counts](../round-008/classification-report.json),[exactresidual](../round-008/unknown-complement.json).

C00B usesBFbankshadow,notBC. DD2C/DE31witnessBF6; DE31startsADC1withincomingA,so04/05incrementclaimrequiresA=old04(A3),old05=84,Cclear,bank5mapped→known84A4header4. DDB8adds4+incomingcarry. 19C1Dtwo-frameescape/CCE4savedresponsecontractremainconditional. C104ordinal4→AA27writesOtherPtrfields20/21; wrapperrestoresBF4beforebank4B38E. Full941AgridloopmatchedPHA/PLAfinitehalving; directsecondary941Aentrystillrequiresstackprecondition. Primary133EFprefixandallpriorC0EF/B4FCprimary-secondaryexplanationspreserved.

35synchronousannotations/validate/save/export completed before freshcheckpoint round-008-disassembly,byte_identical=true. Map/state362ae6f3228daf33fdba90bcccbda05ca3f498ef1b155db04b28637ec74a5faa; unchangedROM3ff7f1d20d8e13c6d10b757c5b8d3edffb87d907e5ff0591b0806fd1d0f1c1c2. [Verification](../round-008-disassembly-verification.json).

Next fullcurrent-sourcecommentary must review allcurrentCode/Data and preserve prior3179records/1439units byphysicalidentity;497newCodebytes require readable naming/comments. Priorfullreadablesource035b63b08bc841b11599bf4b70e6ab3d591a75b31fc1496abb4f7d5831431871 andR7commentaryverification remain historical,notcurrentmapcompletion. Finaleditorialpending. Thenlocalizedredirect: residualscopedBC40/B2E5/PLP/opcode4/mixedbarrierswith[R7deferredavenues](../redirect/r7-20261211-residual-review/deferred-avenues.md),notterminalexhaustion.

Executioncoverageunchanged;actualfetch/naturalentryunclaimed. No unchangedgameplayreplay/nojustifiednewplayerinitializer. No toolkit issues found:0confirmed/suspectedbugs,0groundedmissingfeatures,noblocker;[report](../toolkit-issues.md). No toolkit/ROM/commentarysourceedits,publication,archive,deletionorcleanup. Allstate/traces/source/assetslocal.
