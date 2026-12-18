# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly · pass-001 verified

ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).

All regions Static. Physical half-open offsets include header. Header [0,16) 16 data. PRG 0 [16,8208) 6582 code and 1610 noncode. PRG 1 [8208,16400) 2421 code and 5771 noncode. CHR [16400,24592) 8192 Image. Each bank has zero unknown. Total 9003 code and 15589 noncode (7020 Data, 8399 Image, 170 Text). No incoming leads or rejected leads. No structural residuals. Individual table meanings, natural reachability and source commentary remain separate.

Evidence and reproduction in [classify1.py](classify1.py), [scenarios](scenarios.json) and [gameplay](gameplay.md). Boot vectors and installed NMI handlers supplied code roots. Consumer-checked PRG tables, compact course records, iNES layout and PPU pattern pages bound all other ranges. The menu, stroke play, match, swing, artificial holes 10 and 18, putting screen and round-end message were exercised. Further input permutations have no classification gain.

Configured release inspect and baseline verified [baseline report](baseline-verification.json). map.validate passed, map.save to analysis/state.json, map.export to maps/current.json and python3 run.py checkpoint pass-001 validated and rebuilt [generated source](../generated/pass-001/game.asm) byte-identically. [Verification](pass-001-verification.json) records map SHA-256 dcdf2faa68ae904d0577346d98ecedae6ce3796266351ca5693ad99b11fdf328 and ROM SHA-256 6a513d241e401258add8d56795c8cea13ca7104aad7915338e74c594a2d3387e. Next is independent source commentary and review including BIT overlaps. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Pass 001 evidence detail

NROM [0,1,0,1] maps the fixed PRG pair twice. CPU $C000–$FFFF subtract $BFF0 for physical offsets. $FFFA/$FFFE target $C0A6, saving registers, OAM DMA and JMP ($0002). Reset $C000 disables PPU, initializes RAM and transfers to $DA2F. Vector-only discovery returned 2243 instructions. Y/X passed to $C87E/$C885 install $DAAE, $C6C5, $C59D, $CFB6, $D310, $D096 and $C0B8. $CFC6/CA, $CFE9/ED and $D035/39 also install $CFCF, $D04A and $D096. These consume shared controller, OAM and swing state, then chain to restored registers/RTI or reset SP before state changes. Run python3 analysis/scan1.py daae c6c5 c59d cfb6 cfcf d04a d096 d310 on the initial empty map for static closure. max_instructions 15000, 1000/page, 4334 candidates, no budget exhaustion. Only unresolved diagnostic is indirect dispatch itself. All taken alternate entries inside instructions are BIT-skip idioms at $C195 D430 D9E4 DA05 DF46 FB22 FB81 FC69 FEFE. Primary decode retained, alternate entries consume operands and rejoin at a common boundary, 17 overlapping bytes counted once. $D9E5 SEC / PHP balances PLP on the alternate path. No other code overlaps.

review1.py inspected gap starts, ends, patterns and absolute references. classify1.py records per-range evidence and asserts all 18 hole payloads expand to 30 rows using the actual >=16 row exit (two records overshoot a strict 480-tile count), with attribute choice, seven fields and FF-terminated object triples meeting independent boundaries. All three green streams terminate exactly. $C783–87 and $FFF6–F9 have no established dedicated consumer but are bounded repeated values after RTS or message glyphs. No call, branch or observed conflict. Static map conclusions do not rely on a particular playback being exhaustive.

Independent coverage check against the pass-001 physical code set found no noncode offset among any of the eight traces/*.json samples. Validation used full coverage pages, each below 1000 distinct starts. Scratch scan and gaps can be regenerated from scan1.py and the root list above. No manual reachability inference follows from static classification.

### Round 1 · redirect complete

Input pass-001, verified commentary-001. [Independent control and extent audit, controlled branch and ending trials](redirect/r1-nrom-01/results.md) found no classification conflict. No lead IDs added or updated. Zero unknown throughout, zero proposed or accepted changes. [Handoff](handoff-redirect-001.md) for editorial audit. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
