# Disassembly progress

## Coordinator status
- Round: 3
- Current phase: TERMINAL, whole-ROM complete. See handoffs/final-handoff.md
- Phase log: (one line appended by the coordinator after every phase)
  - R1 disassembly: DONE -> r1-disassembly, byte-identical. ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Leads L-001..L-003 opened. Coordinator reviewed region rationales.
  - R1 commentary: DONE -> commentary/source byte-identical; 1521/1521 regions; coordinator sampled source and accepted readability gate; editorial audit pending.
  - R1 redirect: DONE -> attempt r1-a. L-001..L-003 closed; L-004 (47 commentary corrections) and L-005 (original bugs) ready. No map change. Rejection review inspected and accepted.
  - R2 disassembly: SKIPPED, no structural lead and 0 unknown bytes (goal.md: no empty cycle). Classification stays 100.00%.
  - R2 commentary: the redirect sample of ~100 names/comments found ~30 wrong statements, so round-1 review credit is withdrawn as unreliable; every comment is to be rechecked against the instructions. Round-1 notes saved in analysis/round-1/commentary/.
  - R2 commentary part A: DONE -> banks 7 and 6 fully rechecked (646 comments, 82 wrong and fixed); L-004/L-005 applied; byte-identical.
  - R2 commentary part B: DONE -> banks 0-5 rechecked (857 comments, 61 wrong and fixed); byte-identical; six new static questions for redirect.
  - R2 redirect: DONE -> attempt r2-b. Random sample of 130 comments: 0 wrong, 3 imprecise. All questions answered. L-006/L-007 ready (text only). No counterevidence to classification. Rejection review inspected and accepted; no further redirect avenue would change a class, name or statement.
  - R3 disassembly: SKIPPED, no structural lead, 0 unknown bytes. Classification stays 100.00%.
  - R3 commentary: DONE -> L-006/L-007 applied; editorial audit passed (1521 regions, 1018 units), byte-identical; coordinator reran the audit and map/store validation. No new leads, so no further redirect.


## Round 1 disassembly pass (2026-12-23)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

| Region | Code | Data | Text | Padding | Image | Classified | Unknown | Instructions fetched / decoded |
|---|---|---|---|---|---|---|---|---|
| Header | 0 | 16 | 0 | 0 | 0 | 16 | 0 | - |
| PRG 0 | 3377 | 11435 | 0 | 1572 | 0 | 16384 | 0 | 1291 / 1610 |
| PRG 1 | 6426 | 7925 | 1106 | 927 | 0 | 16384 | 0 | 1403 / 2689 |
| PRG 2 | 2425 | 13911 | 48 | 0 | 0 | 16384 | 0 | 925 / 1192 |
| PRG 3 | 661 | 15339 | 41 | 343 | 0 | 16384 | 0 | 209 / 231 |
| PRG 4 | 2705 | 6848 | 0 | 6831 | 0 | 16384 | 0 | 1023 / 1230 |
| PRG 5 | 4884 | 10306 | 267 | 927 | 0 | 16384 | 0 | 1580 / 2186 |
| PRG 6 | 13120 | 1993 | 0 | 1271 | 0 | 16384 | 0 | 4071 / 6089 |
| PRG 7 | 11752 | 3360 | 0 | 1272 | 0 | 16384 | 0 | 4463 / 5420 |
| CHR (32 x 4 KiB) | 0 | 0 | 0 | 0 | 131072 | 131072 | 0 | - |

Decoded instructions exclude the leftover duplicate code in banks 1, 3 and 5 (1099 bytes), which is Static.

- Map: 1521 regions, 895 code. 492 code regions (16642 bytes) are Observed because every instruction in them was fetched; all others are Static.
- Execution coverage is separate: 14965 of 20647 decoded instructions (72.5%) fetched, largely in artificial-state scenarios (scenarios.json).
- Verification: map validated; `python3 run.py checkpoint r1-disassembly` ok, rebuild byte-identical, map_sha256
  b6286e6534a03f4a50e0ab55df15b9d797ee7b5b5680752a0a3b962ec4b43d33 (analysis/r1-disassembly-verification.json).
  It supersedes r1-pass-001, which has older labels.
- Checks: no overlapping instruction starts, no unresolved banked target, no fetched PRG instruction outside the static set.
- Leads: none existed as input. L-001 to L-003 were opened (reachability and labels only, 0 bytes) and not attempted.
- Data is 27% of the ROM. Several tables have a generic or tentative role; see investigation.md.
- Overall status: incomplete. Byte classification is done, but commentary/readability gates have not been run and
  the open questions below classification remain. Toolkit findings: [toolkit-issues.md](toolkit-issues.md) (TI-001, TI-002).

## Round 1 commentary pass (2026-12-23)

- All eight PRG banks and the CHR banks named and commented from authored notes; 1521 of 1521 regions marked reviewed, byte-identical.
- 0 address-derived symbols, 0 undocumented JSR entries, 0 unnamed RAM operands. Generic Tmp0-Tmp23 remain. Large graphic data is described by
  format only. No emulator run in this phase; meanings are static readings.
- The phase-1 description of the CHR windows was reversed; see commentary/uncertainties.md. Handoff: handoffs/round-1-commentary.md.

## Round 1 redirect pass r1-a (2026-12-23)

- ROM classification unchanged: 262160 / 262160 bytes, map sha256 b6286e6534a03f4a50e0ab55df15b9d797ee7b5b5680752a0a3b962ec4b43d33. No map correction proposed.
- Leads L-001 to L-003 closed. Ready: L-004 (47 commentary corrections), L-005 (three original bugs).
- Natural milestones added: bunt, steals, pinch hitter and runner, a full two-pad game, ten-run endings for both sides, password accepted, tournament of simulated games.
- Handoff: handoffs/round-1-redirect.md. Toolkit: TI-003 added.

## Round 2 commentary recheck, part A (2026-12-23)

- Commentary only. Map, state and ROM unchanged; rebuilt source byte-identical.
- L-004 and L-005 verified and applied: C-01 to C-47 applied. Further number tables and 24 indexed operands no longer print as unrelated symbols.
- Banks 7 and 6 rechecked: 646 comments, 82 wrong and corrected, 30 sharpened, 23 added. ram.txt: 14 of 363 entries wrong.
- One bounded run: a runner on second with first empty keeps his base when the batter is hit (analysis/redirect/r2-a/walk.py, w2.py).
- Remaining: part B, banks 0 to 5. Handoff: handoffs/round-2-commentary-a.md.

## Round 2 commentary recheck, part B (2026-12-23)

- Commentary only. Map, state and ROM unchanged; rebuilt source byte-identical, 1521 of 1521 regions. No emulator run.
- Banks 0 to 5 read completely: 857 comments, 61 wrong and corrected, 60 sharpened, 13 added. SERIES_* and KEY_* values are right.
- With part A every PRG comment has been compared with its instructions once. Editorial audit still pending.
- New questions for redirect, one of them a possible crash on the two-player team map: handoffs/round-2-commentary-b.md.

## Round 2 redirect pass r2-b (2026-12-23)

- ROM classification unchanged: 262160 / 262160 bytes. No map correction proposed; map, state, ROM, toolkit and commentary not edited.
- 130 sampled comments checked: 0 wrong, 3 imprecise (redirect/r2-b/sample.txt). All seven questions of part B and 7:EED3 answered, six of them in natural play.
- Ready: L-006 and L-007, ten commentary texts. Milestones added: field shift, squeeze, 100-run ending (artificial score).
- Handoff: handoffs/round-2-redirect.md. Toolkit: TI-004 added.

## Round 3 commentary pass (2026-12-23)

- Commentary only. Map, state and ROM unchanged; rebuilt source byte-identical, 1521 of 1521 regions.
- L-006 and L-007 verified and applied: D-01 to D-10, U-01, U-02.
- Editorial audit completed: all code, constants, RAM names and CHR headers read by a fresh reader; data at format level. One comment contradicted
  its code, one stood on the wrong line; 148 raw operands named, 50 label lines renamed, 39 comments added. Details: commentary/editorial-audit.md.
- review.json now has 970 units over 895 code regions (commentary/tools/units.py). No emulator run in this phase.
- `commentary.py audit`: ok, 1521 regions, 1018 units (970 code, 48 data). Toolkit: TI-005 added. Handoff: handoffs/round-3-commentary.md.

## Archive repair (2026-12-23)

- 361 quoted text rows in banks 1 to 5 respelled as hex so that scripts/archive.py accepts the source. Values, labels and line numbers unchanged;
  rebuild byte-identical, audit ok. Details: commentary/archive-repair.md.
