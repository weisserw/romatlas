# Non-code candidate inspection
All intervals below are physical file offsets, end exclusive; CPU=physical+$7FF0, effective fixedPRG[0,1,2,3]. Frozenmap unchanged. Practical inspection comprises exact raw74range listing, nearby commented source, direct-residual-references.json and consumer-windows.txt; immediate/indirect consumers below supply references missing from direct-operand scan. Exclude both code graphs and lone ambiguousRTS physical0431. Proposal is Static Data, not Observed and not original source-object extents. A consumer-selected prefix does not by itself prove table extent: where a whole interval contains extra records/bytes, bounded non-code pattern and neighboring code barriers support genericData independently, without claiming exact schema or selector domain.

## Large connected families
- $1B28:$2803 (CPU9B18:A7F3): 3,291bytes of column-definition pointers/5-byte column records, segment/overlay pointer lists and repeated tile/attribute records. Accepted95F2:9630 explicitly installs bases9B18,A163,A1DF,A245,A2C1,A3AD; accepted9421/9433 expansion uses5-entry column definition and downstreamtile definitions. Raw block inspected throughA7F2: pervasive repeated5-byte records, pointer arrays, small tile IDs and packed metadata; no coherent intervening routine/control-flow entry or conflicting code root. Boundaries: precedingacceptedcode ends9B18, followingA7F3 is named animationflag helper. Specific subdivisions remain partly unresolved; propose one mixedworldgraphicsData interval, not one exact table.
- $4494:$4A8F (CPUC484:CA7F): 1,531bytes actor animation pointers/headers/durations/metasprites. AA97 selectswordpointer; four-byteheader, framepointers; AAE6 reads selectedframe; AB53/AC19 decode piece rectangles/flags. animation-format.json evaluates64pointer slots fromC484 to firstheaderC504 (onezeroentry); header family lies within C504:C6F8; zero-frame/static headers still supply frame-zero pointer. Minimal footprints leave two extra pointer-looking bytes C53A:C53C after count-one C534, so a perfectly contiguous header partition is not asserted. DurationbytesC6F8:C737; framepiecesC737:CA7F; first/lasttile records matchpieceformat. No claim that everyID naturallyselected; zeroheaderduration pointers deliberatelyretained. Wholeblocknoncode supported by coherent pointer/header/piece patterns and separateconsumers, endingexactlybeforeCA7F clearsceneslots. Header parser initiallycountedzero-frameheadersas4bytes; staticframezero stillrequiresone frameword, so do not inheritthat incorrect footprint.
- $6F84:$7371 (CPUEF74:F361): 1,005bytes room column definitions/listdata/tile metadata. EE13:EE21 explicitlyinstallsEF74columnbase/F145tilebase; EE44:EE50 derives18-byte roomlistbaseF07D. Repeating5-byte column records, low-ID lists, and5-bytegraphics records continue throughF360 beforeF361rewardcode. Someunused/aliascells/precisesubtableextents remainunresolved; wholeblockgenericmixedroomgraphicsData supported independently. Do not force18-byte partition to consume everybyte (F07D:F145 difference200 isn'tdivisible18).

## HUD, layout and graphics constants
01BD:01C1 bankwritebytes00,01,02,03, consumed81A6/81A9.
0875:092C HUD5-bytetransferdescriptors plus referencedglyph/fill payloads,87C6consumer; packedPPUaddresses and repeatedFF/smalltilepayloads unlikeinstructions. Exactdescriptor/payloadsplit notasserted forwholeblock.
0A23:0A3B four6-byte statusOAMdescriptors consumed89C2:8A0E.
0A79:0A91 six4-byte overlayrectangles via immediatepointer8A2D/8A31 to8A69, shared8A37decoder.
0AB2:0ACA six4-byte itemrectangles via immediate8A95:8A9B pointer8AA2.
0B34:0B3C twofixedOAMrecords;8B15 boundedcopy8bytes.
0B52:0B58 portraitstartingtiles;8B2F counselorindex.
0C30:0D00 layoutpointerwords, FF-terminatedpackedrectangles and literaltiles.8BC3:8BDB consumer; nofallthrough after precedingRTS or into following8CF0entry.
11AA:11B8 scrollstep/divisor pairs9187consumer.
1895:18A4 scenetoCHRbankbytes987Aconsumer;18F4:190C paletteindices98C5consumer.
3F5F:3FAF 20repeated4-byte equipmentoverlaypieces; BB31framepointerlists pointBF4F/BF57/.../BF97, BAD0:BB30 feedsAB2Crenderer. Thisindirectconsumerresolves lackofdirectreferences.
6241:625B mapmarkerY/XpairsE212/E228;6275:627B sixcounselorXpositionsE254.
62E4:634D mappackedlayoutpointers andFF-terminatedrecords E2B9/E2C7; tailendsFFimmediatelybeforeE33Dcode.
643A:6471 paletteheaders/resourceandPPUdestinationrecords plusshortFFterminatedRLE; E3A7:E3DD consumer. GenericDataforcombinedblock, noinventeduniformstride.
6611:6614 threepaletteflashcolors E5EC;662D:663D fourpalettequartets E604immediatepointerE61D.
6661:66AD nineteen4-byte actorinitializationdescriptors E62Dconsumer, includingendingactorID12.
6738:680A CHRresource3-byte and7-bytedescriptorfamilies E6FE/E6B6. EffectiveCHRstorage explicitlyseparatefromfixedPRG. ExactlyboundedbyE727RTS andE7FAcode; mixeddescriptorData, notclaimallglobalAselectorsvalid.
6D4A:6D4B onebyte39 explicitlyaddressedbyimmediatepointerECD0/ECD4 asA-buttonpageprompttile; notunreferencedopcodeinference.
6DA0:6DD2 roomcolumnorderand4-bytepairedPPUaddressrecords; EDC9/EDCD installED90orderbase andEEDA:EEEC readED9Aquadruplets.
7628:7658 twelve4-byte pickupmetasprites, F601:F614 kindminusone*4+F618 pointerbuild; matchingpackedrectangles, flags andboundedneighborF648audioinitialization.

## Player, event, combat and actor constants
2EC5:2EC7 encodedAEB6fabricatedreturnword consumedAE9B/AE9F; returnactualAEB7.
3043:305B inertia/acceleration/counselorcapbytes AFF9/AFD9/B021/B008;3278:327E sixcounselorspeedsB264;32B3:32BB coastspeed/budgetpairsB296/B29C.
3555:359B jumpparametertriplets plus twozero-terminatedmotionscripts B515/B51B/B521 andC413consumer. GenericDataacrossmixedobjectstride.
35B5:3650 eventscriptwordpointers andtwo-bytepackedrecords/FFpointerloops B596/B59C andB87Adecoder. 37FC:3803 eventlossamountlookupB7CF.
3885:388A small00/01constantbytes betweenRTS/B87Aentry; B844/B848 explicitlyusesB878asdecimal01subtrahend, earlier3bytes00,00,01 retaingenericData meaningunresolved. No codeflowentryorcoherentinstructions throughthis low-valuedrun.
393F:3949 tenentrycounselorshufflepermutation B914 boundedX<10.
3A6A:3AE0 sceneexitpointerwords andsectorbytes/negativeencounterIDs B96C/B971/B979. DataendsbeforeBAD0overlaycode.
3B41:3B93 equipmentoverlaypointerlists andnullpadding BAD5/BADA;3BFC:3C24 roomIDlookupgroups/nullbytes BBD5.
3EA4:3EAA sixcounselorencounterspeeds BE71.
4129:412E fivecollisiontranslationbytes C113.
41A2:41AE itemkind/animationpairs C149/C14F.
4253:42C4 damage/speed/itemmotionpointerrecords, zero-terminatedmotionpayloads C1FE/C204/C218/C226/C22C/C413. ExacttablebreaksnotrequiredforgenericcombinedData. 4336:433A twoslot6kind/animationpairs C30C/C312 innewactorgraph.4368:436B itemexpiryframeIDs C337.
4B1F:4B21 fabricatedreturnCB10->CB11 consumedCAF5/CAF9.
4B65:4B7F thirteenactor-kinddispatchwords CB02/CB07, boundedatCB6Fhelperentry; state/kinddomainsnotassumedglobal.
4BEB:4BEE threeday-dependententrancespeeds CBD1;4C8E:4C94 sixcounselordefeatthresholds CC58.
4CFD:4D17 zero-terminatedmotionpairs CCED/CCFA addressedbyD090selectionhelper andC413decoder.
4E49:4E85 day/scriptpointerlists and FE/FFactorcommandstreams CDE0/CDE5/CDFBconsumers.
4F13:4F1B eightanimationIDs CF03lookup,CEEF index1..8 overlapsfirstbytefollowingCF0Bcode at index8? Check raw: CEDE initializescountermod8 thenINC; lookupCF03+1..8includesCF0B=$A0 instruction opcode. This affectsclaimofselectedtableextent, notnon-codeCF03:CF0B pattern; do not invent ninthData byte or changeCF0Bcode.
4FA7:4FBB,4FD5:4FDE,5029:5043 movementcommandpairs/zeros withD090wordrootsCF97,CFC5,D019,D022,CFA8 andC413decoder. Fullnoncodepattern extendsaroundreferencedsubobjects; exactobjectstartsnotthewholeblock.
50A0:50AE sevenmotionpointerwords D080/D086;50C0:50D0 eightinitializerpointerwords(onesentinelnull)D0A3/D0A8. Newgraphvalidatestargetcontracts; no entryfornull.
5131:5141 eightoffscreen16-bitXvaluesD0CF/D0D5;5176:517E eightXlowsD145;520B:520F fourYbytesD1DF;522D:5231 fourYbytesD204.
54E6:54EC sixcounselordamage-thresholdbytesD4B0.
558B:5613 boss/daymovementpointertable and variablelengthcommands/sentinels consumedD569/D56F,D383:D3FC; excludesrootedD603endingcode.
57F3:580B threeday*eightcountervaluesD7B6;581D:5853 motionpointerwords andzero-terminatedrecordsD7FD/D803/C413;588F:5892 threedaypaletteIDsD878.
5B11:5BE8 scene/variantspawnpointerarrays andloopingbytecode consumedDADA/DADF/DAE9 andspawnservice. Pointer-bearingrecords/low-valuedcommands coverwholeboundedinterval endingDBD8code.
5DEA:5DFA fourplayercollisionquadruplets DDB7/DD...;5EAB:5EAF fourpointpaddingbytes DE68:DE8F.
5EF9:5F2D thirteenfour-bytekindcollisionextentrecords DEAF/DEB6immediateDEE9base.
5F3D:5F4B damagevaluesDF23;5F5B:5F68 thresholdbytesDF41;5F78:5F85 contactdamagebytesDF5E.
73A3:73A9 rewardselectionbytesF378;7419:7440 fourspawnXYpairsF3F9/F3FE anduploadedRAMpointerwordsF3B0/F3B5, includesfinalzero/aliasedterminalbyte.753A:7546 equipmentselectionbytesF515 andsmallconstanttail; six/12entrysemanticextentunresolved, entireboundednoncodepattern clear.

## Retained uncertainty
Physical0431:0432 CPU8421 byte60 betweenaccepted8420RTS and8422code. StandaloneRTSstub versus literal60data is materiallyambiguous withoutentry/use evidence. No fallthroughfrom8420. RetainUnknown. No otherdata candidate relies only onnonexecution or rawexportgap; exactremainingproposal/ledger recordscomputedfromfrozeninternalmap.
