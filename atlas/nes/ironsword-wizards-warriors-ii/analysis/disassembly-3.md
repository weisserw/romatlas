## Round 3 disassembly — incomplete

[Pass script](pass3.py) restored pass-002. [Lead history](leads.json), [gap walk](redirect/r2/result.txt), [controls](redirect/r2/refine.txt), [prior checks](redirect/r1/check.txt). References below use pass-002 commentary line numbering. Physical offsets include header. Window 0 slots [0,1,2,3], window 7 [28,29,30,31].

* R1-DOUBLE $3B686, 7:B676. Accepted Static. State zero jumps from B5D0 to B677, bypassing both returns. Other states have balanced stack including PHA/PLA around page math and six branches to B675. Same dispatch family has two consecutive exits at D09A/B and BDF1/2, the latter also after a page-two store. A second no-op handler fits this return frame and the independent single-byte gap pattern, including odd B677 with no alignment rationale. Image lookup bounds exclude an extension. No second selector inferred.
* R1-DOUBLE $052C3, 0:D2B3. Accepted Static at lower confidence. JSR CheckHorizontalStep at line 10335, movement call balanced, five branches to D2B2. Independently bounded right side by matched Y and X low-byte load/subtract then page/borrow and sign tests through D2FB. D2B4 starts the Y load. This yields the same page-two store / branched return / single extra return as above. The common stack contract plus repeat across unrelated subroutines and all four unentered singleton gaps having the same $60 favor empty returns over isolated scalars. Alignment at D2B4 possible but inconsistent across these examples. No result semantics assigned to the stub.
* R1-WAIT $0584E, 0:D83E. Blocked. Correct [r2 review](redirect/r2/review.md) here. Both JSRs at lines 881 and 12989 call StartSceneTransition which returns at D77F before 32 palette bytes. D7A0 PrepareDisplayRecordEighty is entered by JMP at lines 1404,1879,1984. Stack resets at lines 7641,8555,1962 precede paths through TickDisplayDelay, PlayFrame and TestEndingRoute respectively. Balanced local saves and JSR $8C66 at D838 do not create a continuation after the D83B JMP $87F1. No other of 23 wait jumps in this reading copy has a trailing RTS. Eight calls anchor D83F, palette indexing stops at D79F. Singleton comparison favors a spare RTS but the entered controls are biased toward routines with return frames. Without a matching nonreturning example or separate stub contract this remains ambiguous versus a detached constant. No inference of nonexecution.
* R1-COLOR $03155, 0:B145 stays blocked per r2. Eight stepped values after B13C RTS and before B146 area handler leave a possible ninth parameter or separate return. No immediate transfer before it, no identified reader. Reassess with heterogeneous trailer or return evidence.

All neighboring targets covered. Reused [scenarios](scenarios.json) through later areas, boss, ending and credits. No new gameplay or artificial edits. No discriminating input path identified and forcing PC would only test RTS behavior. Commentary next, including the area 15 selector observation in r2. Redirect may compare isolated slots after nonreturning transfers independently of stack-based comparisons.

### Pass 003 measurements — incomplete

[Evidence and decisions](disassembly-3.md). R1-DOUBLE verified both Static returns, R1-WAIT blocked after correcting the caller attribution, R1-COLOR unchanged. Reused progression. 54,771 code and 207,387 data including header and padding. Every region has evidence and unique physical coverage checked. No new execution, 4364 sampled ROM instruction starts including artificial cases. [Checkpoint](pass-003-verification.json) validated, saved, exported and rebuilt byte-identically to ee026cae8fb9953cb22cef92313d429aa4c8600f05c699ef47e22061518f691e. Map SHA256 3458880a7e008968dcdfa545fb327ecb51881ac79a093688ff8001402dd94456. [Toolkit](toolkit-issues.md) one existing missing feature NES-1, no bugs or blockers. Disk 24 GiB free and scratch 4.8 MiB before and after. Commentary next.

Bank, code, data, classified, unknown, remaining physical offsets in hex

```
1223 regions, 9159 Observed bytes
header 0 16 16 0 
0 27252 5514 32766 2 03155 0584E
1 4338 28430 32768 0 
2 4096 28672 32768 0 
3 1564 31204 32768 0 
4 2760 30008 32768 0 
5 896 31872 32768 0 
6 499 32269 32768 0 
7 13366 19402 32768 0 
ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).
```
