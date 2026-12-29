# Progress

- Round: 4. Phase: commentary. Status: complete, editorial audit passed (commentary/editorial-audit.md, commentary/audit.json).
- Latest checkpoint: `pass-007`, byte_identical true, ok true (analysis/pass-007-verification.json). Earlier: baseline, pass-001 to pass-006, all verified and unchanged.
- State: analysis/state.json equals maps/current.json and maps/pass-007.json.

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

Execution coverage (separate from classification): 39279 of 73288 code bytes executed (53.6%); 17395 by controller input alone, the rest only after RAM patches. Coverage is sampled, so a byte not listed may still have run.

All bytes have a classification. Eight of them (unused RTS bytes) rest on static inference alone; 08:84D6 and 08:8F84 are the weakest. Full
understanding is a separate matter: L014 lists 447 data bytes without a known reader, some table lengths are inferred from a
neighbour, and the uncalled routines of L003 still have no known caller.

## Round 4, commentary phase
Input pass-007. Map, state, classification and ROM not changed. Handoff: analysis/handoffs/round-4-commentary.md.
- L021 applied. New boundaries named. 8,074 regions and 4,367 routine units reviewed; byte identity verified.
- All sprite sets compared with their pictures: about 18 groups of wrong meanings corrected.
- 164 comments with counts read against the code: one more error, six made more exact.
- Toolkit: no new issues.

## Round 4, disassembly phase
Input pass-006. Changes: analysis/round-4-changes.json. Handoff: analysis/handoffs/round-4-disassembly.md.
- L019: four finer splits applied in banks 10 and 16.
- L020: the length word of the screen map moved from the column table to the screen map in 22 rooms.
- No byte changed kind, provenance or confidence. 8,072 regions became 8,074. The per-bank counts and the execution coverage are unchanged.
- No gameplay was run. No new leads.
- Toolkit: no new issues. Three known ones are in analysis/toolkit-issues.md; none blocks work.

## Round 3, redirect phase
Input pass-006. Map, state, commentary source and ROM not changed. Handoff: analysis/handoffs/round-3-redirect.md. Records: analysis/redirect/r3-attempt1/.
- Independent sample, seed 904177: 5 of 129 items wrong (3.9%; round 2: 22%). Corrections are in L021.
- Finer boundaries (L019) and the length words of the room maps (L020) are proven but optional. No byte changes kind.
- The 29 places that mix ADC and SBC were read; no comment is wrong.
- The continue screen exists and works when forced, but no path reaches it.
- Toolkit: no new issues. Three known ones are in analysis/toolkit-issues.md; none blocks work.

## Round 3, disassembly phase
Input pass-005. Changes: analysis/round-3-changes.json. Reasons: investigation.md, last section. Handoff: analysis/handoffs/round-3-disassembly.md.
- L016: seven groups applied.
- L018: three screens over all ROM table reads found 20 more groups with wrong boundaries; all corrected.
- One byte changed kind: 08:8F84, Data to Code.
- Coverage: 528 opcodes never seen before, from the junk exit and cape routes.
- Toolkit: no new issues. Three known ones are in analysis/toolkit-issues.md; none blocks work.

## Round 2, redirect phase
Status: complete. Input pass-005; map, state, commentary source and ROM not changed. Handoff: analysis/handoffs/round-2-redirect.md.
- Consistency: 33,291 instructions decoded with a separate opcode table; 7,968 targets, 288 handler entries, 1,790 zone handlers, 47 far calls and 2,104 code words, 0 wrong.
- L016 (ready): seven groups of tables are split in the wrong place. Kind stays Data.
- L017 (ready): 17 of 78 sampled comments had an error (11 of 45 routines, 6 of 33 tables); more were found outside the sample.
- With input only, the junk was left by its MAP sign and a Bartman cape was picked up. Both replay to the same end state.

## Round 2, disassembly phase
Input pass-004. Changes are listed in analysis/round-2-changes.json; reasons are in investigation.md.
- L010: all seven bytes accepted as Code, each on its own evidence. No other byte changed kind.
- L011, L012, L013: applied, with two corrections (room swap records; last instrument envelope).
- Coverage: 6,765 more code bytes executed in the scenes the redirect phase reached; 2,952 new opcode addresses, none against the map.
- Scratch reduced from 82 MB to 20 MB. Kept: cited pictures, map1.snap, menu.snap and the round-1 coverage files.
- Toolkit: no new issues. Three known ones are in analysis/toolkit-issues.md; none blocks work.

## Round 1, commentary phase
Status: complete for this phase. Every generated name is replaced (0 left, `naming_issue()` clean), all code is commented, no region
is pending in commentary/review.json, and commentary/source rebuilds the ROM byte for byte. Solid boxes were compared with the room
pictures and music was read as decoded note listings; methods are in commentary/progress.md. The editorial audit is pending for
final cleanup. Classification was not changed. Handoff: analysis/handoffs/round-1-commentary.md.

## Round 1, redirect phase
Status: complete. Input pass-004. The map, the state and the commentary source were not changed, so 7 bytes are still unknown.
Four leads are ready as one batch: L010 (7 bytes), L011 (table boundaries), L012 (readers found), L013 (labels). Boss defeats, stage
exits, both endings and Bartman flight have now been observed, mostly in artificial states. No new opcode coverage was collected, so
the coverage figures above still date from pass-004. Next: a disassembly round, then commentary.
Handoff: analysis/handoffs/round-1-redirect.md.

## Round 1, disassembly phase (as recorded at pass-004)
ROM classification: 100.00% (393225 / 393232 bytes classified; 7 bytes unknown).

Execution coverage (separate from classification): 31320 of 73280 code bytes executed (42.7%); 8320 by controller input alone, the rest only after RAM patches.

The percentage rounds to 100.00% but 7 bytes are unknown.

**Correction:** the 100.00% reported at pass-003 (0 unknown) was wrong. 82 code bytes had been filed as data by the "table ends at the next consumer or neighbour" rule, and 7 lone $60 bytes had been called code without enough evidence. See investigation.md.

Classification does not mean full understanding. 463 data bytes have no known consumer (inspected, not plausible code), 7,045 data bytes sit in tables whose length is inferred from a neighbour (re-screened for code), and 1168 code bytes are reachable only from routines with no known caller. Both groups are labelled that way in the map.

## Per-bank counts (pass-006)
| Bank | Code | Data | Text | Padding | Graphics | Unknown | Code executed | of which input-only |
|---|---|---|---|---|---|---|---|---|
| PRG 00 | 4281 | 3911 | 0 | 0 | 0 | 0 | 937 | 0 |
| PRG 01 | 3439 | 4327 | 0 | 426 | 0 | 0 | 503 | 0 |
| PRG 02 | 2048 | 6144 | 0 | 0 | 0 | 0 | 1269 | 0 |
| PRG 03 | 4478 | 3574 | 0 | 140 | 0 | 0 | 922 | 0 |
| PRG 04 | 5902 | 2284 | 0 | 6 | 0 | 0 | 2078 | 0 |
| PRG 05 | 205 | 6914 | 0 | 1073 | 0 | 0 | 66 | 0 |
| PRG 06 | 5367 | 2826 | 0 | 0 | 0 | 0 | 3033 | 1514 |
| PRG 07 | 4038 | 2205 | 1161 | 787 | 0 | 0 | 3020 | 1120 |
| PRG 08 | 5218 | 2974 | 0 | 0 | 0 | 0 | 1703 | 0 |
| PRG 09 | 2696 | 4841 | 0 | 655 | 0 | 0 | 1733 | 0 |
| PRG 0A | 119 | 3987 | 4086 | 0 | 0 | 0 | 113 | 111 |
| PRG 0B | 0 | 620 | 7092 | 480 | 0 | 0 | 0 | 0 |
| PRG 0C | 0 | 8192 | 0 | 0 | 0 | 0 | 0 | 0 |
| PRG 0D | 0 | 5502 | 0 | 2690 | 0 | 0 | 0 | 0 |
| PRG 0E | 0 | 8192 | 0 | 0 | 0 | 0 | 0 | 0 |
| PRG 0F | 0 | 5309 | 0 | 2883 | 0 | 0 | 0 | 0 |
| PRG 10 | 5794 | 2400 | 0 | 0 | 0 | 0 | 3510 | 1197 |
| PRG 11 | 5538 | 515 | 0 | 2137 | 0 | 0 | 2767 | 1017 |
| PRG 12 | 0 | 8192 | 0 | 0 | 0 | 0 | 0 | 0 |
| PRG 13 | 0 | 7697 | 0 | 495 | 0 | 0 | 0 | 0 |
| PRG 14 | 2853 | 5339 | 0 | 0 | 0 | 0 | 1751 | 1606 |
| PRG 15 | 0 | 7801 | 0 | 391 | 0 | 0 | 0 | 0 |
| PRG 16 | 1286 | 6905 | 0 | 1 | 0 | 0 | 626 | 0 |
| PRG 17 | 6569 | 1241 | 0 | 382 | 0 | 0 | 4793 | 2972 |
| PRG 18 | 0 | 8192 | 0 | 0 | 0 | 0 | 0 | 0 |
| PRG 19 | 0 | 7941 | 0 | 251 | 0 | 0 | 0 | 0 |
| PRG 1A | 0 | 8192 | 0 | 0 | 0 | 0 | 0 | 0 |
| PRG 1B | 0 | 8126 | 0 | 66 | 0 | 0 | 0 | 0 |
| PRG 1C | 0 | 8192 | 0 | 0 | 0 | 0 | 0 | 0 |
| PRG 1D | 953 | 4351 | 0 | 2888 | 0 | 0 | 0 | 0 |
| PRG 1E | 6518 | 1675 | 0 | 0 | 0 | 0 | 6182 | 5308 |
| PRG 1F | 5986 | 976 | 0 | 1229 | 0 | 0 | 4273 | 2550 |
| CHR ROM | 0 | 0 | 0 | 0 | 131072 | 0 | 0 | 0 |
| Header | 0 | 16 | 0 | 0 | 0 | 0 | 0 | 0 |

## Resume
The map is made by `python3 -B analysis/tools/r4_apply.py --write` from maps/pass-006.json; then checkpoint under a new name. Do not run
r2_apply.py or r3_apply.py with --write: they would rebuild pass-005 or pass-006. annotate.py and report.py belong to pass-004: running them would undo round 2, so both now stop
unless ROMATLAS_ALLOW_PASS004=1 is set. Coverage of redirect scenes: tools/r2_cov.py. Scene snapshots must be made again, in the
order given in handoffs/round-1-redirect.md.

## Commentary round 2
Complete on the pass-005 baseline. 7,942 regions, 0 pending; `editorial_audit` pending. Byte identity verified. Round 1 is kept in
analysis/round-1/. Classification is unchanged. Details: commentary/progress.md, commentary/uncertainties.md and
analysis/handoffs/round-2-commentary.md.

## Commentary round 3
Complete on the pass-006 baseline. 8,072 regions and 4,367 routine units, 0 pending; `editorial_audit` pending. All hand-written claims
were checked again and about 308 corrected; L017 is applied. Classification is unchanged. Details: commentary/progress.md,
commentary/uncertainties.md and analysis/handoffs/round-3-commentary.md.

## Coordinator: terminal handoff
Workflow finished after round 4 at checkpoint pass-007. No ready leads. The round 3 redirect assessment was reused because round 4 applied
all of its items and raised no new lead. See analysis/handoffs/final-handoff.md.
ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).
