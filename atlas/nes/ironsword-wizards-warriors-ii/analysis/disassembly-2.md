## Pass 2 — incomplete

Restored pass-001b. [Independent annotation checks](pass2.py), [prior review](redirect/r1/review.md), [lead records](leads.json). All four ready leads verified structurally. Static only, no new entry or reachability claim. AxROM window b supplies slots 4b through 4b+3.

* R1-NMI, file $0FFF3–5 through $3FFF3–5 every $8000, windows 1–7. Compared the eight $FFDD prefixes and NMI vectors and the identical nine-byte reset templates. Both switch to zero and place a three-byte jump immediately after STA $8000. Alternate $FFE3 JMP $FFFF copies fit this same template up to $FFE6, explaining the otherwise isolated $4C before fill. Model no edge to $FFFF. Effective callback fetch uses window zero.
* R1-PLAYER, $04F8D–F. Between window zero $CF7A JMP $D00E and $CF80 player case, decode JMP $CFD3. Independent $CFCB repeats that exact jump after storing motion mode. The status test can itself transfer to $D00E with the same slot zero and return frame, strongly favoring paired tail transfers over embedded constants.
* R1-PROBE, $10FD3–4. Window two $8009 points to $8F76. Verified PHP after conditional pushes and PLP before conditional pops. Clear path ends at $8FC2. Separate CLC RTS fits the negative result ABI with no outstanding saves, bounded by that return and $8FC5 probe. Compare $9063 and window zero $D1A1. Bank restore PLA and stores preserve carry for player BCS.
* R1-HUD, $03D13. Lower confidence. Window zero $BAC4 supplies a return to mapper restoration at $BAC7. Only three 6C 13 00 60 sequences, each using the same WorkPtr convention, both comparators have explicit empty exits. Position just before the encounter routine and common dispatch contract favor a static empty exit. Independently decoded all 22 split targets at $C4B2 and $C4C8 with high byte displacement 11. All lead into classified display routines, none $BD03.

Connected transfers already covered. Reused [progression](scenarios.json) through encounter and credits. No new inputs, edits or fetches. Optional gameplay lacks a link to these structural cases and forced entry would supply no distinguishing evidence. Four isolated $60 bytes remain ambiguous between constants and returns. Preserve blocked R1-COLOR (pair pattern ends), R1-DOUBLE (prior exits receive branches), R1-WAIT (jump to loop). Redirect should reassess only with distinct contract or data evidence per [residual checks](redirect/r1/review.md). Commentary next.

[Checkpoint](pass-002-verification.json) validated, saved and exported. Byte-identical rebuild ee026cae8fb9953cb22cef92313d429aa4c8600f05c699ef47e22061518f691e. Map SHA256 8e9966cd91f4a8dd757a19358372d143586aa6437458cc1954bf35ca9c19a68c. [NES-1](toolkit-issues.md) one existing missing feature, no bugs or blockers. Disk 23 GiB free, scratch 4.8 MiB before and after.

54,769 code and 207,387 data including header and padding. All regions have evidence, unique byte union checked. Execution unchanged at 4364 sampled ROM starts including artificial routes. Bank, code, data, classified, unknown and remaining physical offsets follow.

```
1221 regions, 9159 Observed bytes
header 0 16 16 0 
0 27251 5514 32765 3 03155 052C3 0584E
1 4338 28430 32768 0 
2 4096 28672 32768 0 
3 1564 31204 32768 0 
4 2760 30008 32768 0 
5 896 31872 32768 0 
6 499 32269 32768 0 
7 13365 19402 32767 1 3B686
ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).
```
