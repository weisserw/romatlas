# Investigation ledger

Current map: maps/pass-004.json, the same file as maps/current.json. Every PRG range is classified, one byte of it only by user-authorized fallback (INV-01); region-level rationale is in the `evidence` field of each region in maps/current.json. Only non-routine decisions are listed here.

## Unresolved

| ID | Range | Status | Evidence and next step |
|---|---|---|---|
| INV-01 | bank 7 CPU $C2D5, file 0x1C2E5, 1 byte | role unresolved; generic data by user-authorized fallback | $60 directly after the RTS at $C2D4 and before routine $C2D6. No caller, branch or table reaches it. A lone return opcode is not enough to call it code. Reviewed in r1-a1 and r3-a1 and accepted as terminal; no next step. In pass-004 the user authorized marking it generic Data (Manual, confidence 0.0). That is a fallback, not evidence: leftover RTS or stray byte is still open. LEAD-03. |

## Classified, weaker evidence

| ID | Range | Class | What is unproven |
|---|---|---|---|
| INV-02 | 5:958E(92) 6:ADCC(37) 7:C007(7) C00E(3) C059(7) C060(3) C157(38) C468(59) D4FF(210) EEBC(14) EFA9(9) F003(18) F043(20) F1AD(15) F65D(36); 568 bytes (first counted as 599, corrected in pass-002) | code, 0.85 | No caller found. Clean decode, valid targets, exact ends. LEAD-05. |
| INV-03 | 0:BE40-BE53 | data | Resolved in pass-002: end of the facade metatiles at 0:$BB80. LEAD-06. |
| INV-04 | 6:A54B-A55F | data | 3 pointers and metasprites; format exact, no reader found, use unknown. LEAD-04. |
| INV-05 | 4:9AD9 and 4:A4AC tails | data | Resolved in pass-002: ends of searchlight paths 1 and 4. LEAD-06. |
| INV-06 | bank-7 code views | code | Resolved in pass-003 (LEAD-08). Up to pass-002 the slot 0/1 banks were only the static walk's first-seen banks. |

## Rejected hypotheses

- Other hits of tools/hidden.py are accidental decodes inside validated data structures.
- Apparent pointers at 5:9874, 5:90C8 and 0:B048 are coordinates or directions, not addresses.
- $0442 bit 3 does not complete a sniper run; bit 4 does.

## Redirect r1-a1 updates

| ID | Outcome |
|---|---|
| INV-01 | Still unknown. Full review: analysis/redirect/r1-a1/unknown-byte-review.md. |
| INV-02 | Structure rechecked, class stays code. 309 more code bytes are reached only through these blocks (877 in total). None was fetched in earlier traces. |
| INV-03 | Resolved: end of the 181-entry facade metatile table at 0:$BB80. LEAD-06. |
| INV-04 | No operand, immediate or pointer refers to it. Data stands, use unknown. |
| INV-05 | Resolved: ends of searchlight paths 1 and 4. LEAD-06. |
| INV-07 | 7:$EF39, $EF5E, $F3C1, $F3CF: have direct callers. The commentary handoff was wrong to call them dead. |
| INV-08 | $EC is always 1 on decoded paths, so 6:$92F7 is unreachable there. |
| INV-09 | Sounds 8-13, 15, 17-20, 24, 28 and dissolve patterns other than 2 have no selector. |

Details: analysis/redirect/r1-a1/static-findings.md.

## Round 2 disassembly updates (pass-002)

| ID | Outcome |
|---|---|
| INV-01 | Unchanged: unknown. No new evidence, not reopened. |
| INV-02 | Corrected. The 15 blocks hold 568 callerless bytes, not 599: in the region at 7:$EEBC only $EEBC-$EEC9 (14 bytes) has no caller, and $EECA-$EEE8 is live (JMP at 7:$EEB9, fetched in traces). Another 309 bytes in 11 regions are reached only through the blocks: 6:$ADF1; 7:$C0B5, $C0C4, $F015, $F073, $F193, $F1A1, $F1BC, $F1DD, $F220, $F22E. Together 877 bytes. Class stays code (0.85), reachability unknown. |
| INV-03, INV-05 | Applied to the map (LEAD-06). |
| INV-08 | Noted in the evidence of 6:$92F7. |
| INV-10 | Never-taken fall-throughs inside live routines, kept as code: 4:$8829; 7:$EF41-$EF46, $EF66-$EF6B, $F3C5-$F3CA, $F3D3-$F3D8. |
| INV-11 | Seven record tables had been cut where a later field is addressed by its own base operand; joined at 0:$80BF, $80F0, $895F; 4:$854D; 5:$924A; 7:$C679, $ED15. Stride and index limit in the reading code give each exact length. |
| INV-12 | Wrong descriptions corrected: sniper start records have 7 bytes, not 6 (4:$8DD5-$8DFB); 4:$A638, $A68D and $A6EE hold searchlight records only (4:$8BA3-$8BD0); $895F records are x, picture, frame count. |

Checks and exact edits: tools/corrections_r2.py, analysis/r2/changes.json.

## Redirect r2-a1 updates

| ID | Outcome |
|---|---|
| INV-01 | Unchanged: unknown. No new evidence; the r1-a1 review stands. |
| INV-06 | Answered, not yet applied (LEAD-08). The effective bank is known for 159 regions, chosen by the caller in 9, irrelevant in 119 that never use $8000-$BFFF, and unknown in 5 that have no caller. The 357 code regions of banks 0-6 already have the right context. |
| INV-13 | Never-taken code inside live routines, kept as code: 7:$C18C-$C19D (room views $40 and up; the largest used is 59), 7:$E610 (7:$C68D does not return), 6:$911B (far call $20 does not return). |
| INV-14 | A fourth visible searchlight gets the sniper shot at without being drawn. The path ranges rule out four at Lieutenant and allow one set at Captain and three at Commander. |
| INV-15 | 7:$DD24 compares with a leftover in $63 (an earlier note said $64). It held $99 or $A0 in the traced frames, far above the index, so no silhouette tile was lost. |

Details: analysis/handoff-r2-redirect.md.

## Round 3 disassembly updates (pass-003)

| ID | Outcome |
|---|---|
| INV-01 | Unchanged: unknown. No new evidence, not reopened. |
| INV-06 | Resolved, LEAD-08 applied. Of 283 bank 7 code regions, 151 have one bank, 9 have one view per caller's bank, and 123 are unspecified (118 do not read $8000-$BFFF, 5 have no caller). Each region's evidence says why. |
| INV-13 | Noted in the evidence of 7:$C17D, 7:$E600 and 6:$90A4. Correction: the largest room view in 6:$94C0 is 58 ($3A), not 59. |

The bank sets were derived a second time with analysis/r3/bankcheck.py, which executes the bank helpers instead of assuming their effect. It agrees with the redirect result for every region that both cover. Edits and amendments: analysis/r3/apply_contexts.py, analysis/r3/changes.json.

## Redirect r3-a1 updates

| ID | Outcome |
|---|---|
| INV-01 | Still unknown. Second review: analysis/redirect/r3-a1/unknown-byte-review-r3.md. |
| INV-04 | Format rechecked: three pointers and three sprites fill 6:$A54B-$A55F exactly. Data stands, use unknown. |
| INV-09 | All fifteen dissolve patterns set every cell. Only number 2 has a selector. |
| INV-16 | Spare bytes: 4:$A93C is a ninth byte after an 8-byte body mask; 6:$AE16 is an eighth byte after a 7-byte tile block. Data stands. |
| INV-17 | Five tables (40 bytes) are read only from routines without a caller: 5:$95EA, 6:$AE09, 6:$AE0F, 7:$D5D1, 7:$D5D3. Their evidence names the reader and does not claim that it runs, so no map change is needed. |
| INV-18 | All 32 graphics banks have a selector, as their evidence says. |

Script: analysis/redirect/r3-a1/weak_claims.py. INV-18 was checked by reading the bank constants in commentary/source/game.asm.
