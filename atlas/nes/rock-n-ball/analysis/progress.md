# Disassembly progress

## Round 1, phase: disassembly
- Input checkpoint: baseline (raw, byte-identical). Interim: round-1-partial-a.
- Output checkpoint: round-1-disassembly (maps/round-1-disassembly.json, generated/round-1-disassembly).
- Verification: map valid, rebuild byte-identical (analysis/round-1-disassembly-verification.json); input ROM hash unchanged.
- State saved: analysis/state.json, maps/current.json (same hash as the checkpoint map).

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

| Area | Code | Data/Text | Padding | Image | Classified | Unknown |
|---|---|---|---|---|---|---|
| header | 0 | 16 | 0 | 0 | 16 | 0 |
| PRG 00 | 0 | 7634 | 558 | 0 | 8192 | 0 |
| PRG 01 | 0 | 7420 | 772 | 0 | 8192 | 0 |
| PRG 02 | 0 | 7584 | 608 | 0 | 8192 | 0 |
| PRG 03 | 0 | 8144 | 48 | 0 | 8192 | 0 |
| PRG 04 | 0 | 8192 | 0 | 0 | 8192 | 0 |
| PRG 05 | 4903 | 1739 | 1550 | 0 | 8192 | 0 |
| PRG 06 | 1890 | 5685 | 617 | 0 | 8192 | 0 |
| PRG 07 | 1689 | 6287 | 216 | 0 | 8192 | 0 |
| PRG 08 | 1705 | 5524 | 963 | 0 | 8192 | 0 |
| PRG 09 | 1815 | 5380 | 997 | 0 | 8192 | 0 |
| PRG 0A | 1876 | 5714 | 602 | 0 | 8192 | 0 |
| PRG 0B | 3175 | 4447 | 570 | 0 | 8192 | 0 |
| PRG 0C | 2251 | 5863 | 78 | 0 | 8192 | 0 |
| PRG 0D | 2800 | 5037 | 355 | 0 | 8192 | 0 |
| PRG 0E | 6841 | 1351 | 0 | 0 | 8192 | 0 |
| PRG 0F | 5739 | 2422 | 31 | 0 | 8192 | 0 |
| CHR 00-3F | 0 | 0 | 0 | 65536 | 65536 | 0 |

1382 regions; 314 code regions are Observed (every instruction start executed), the rest are Static. Execution coverage: 10118 of 16250 static instruction starts (62.3%), a lower bound because tracing was sampled. No observed start or bank context conflicts with the static map.

"Classified" means structural role and bounds. It does not mean every table's meaning is known: labels such as `table_*` record a consumer only.

- Leads: [leads.json](leads.json). L01, L02, L05, L06 verified; L03, L04 blocked.
- Gameplay checklist: [scenarios.json](scenarios.json).
- Toolkit: [toolkit-issues.md](toolkit-issues.md), three entries, none blocking.
- Next: commentary phase, not started.

## Coordinator notes
- Operational incident (round 1 disassembly): the worker ran `pkill -x romatlas` twice (approx. 21:50-22:30 UTC, 2026-12-27), which matches every toolkit server on this shared machine, including any owned by the concurrent /root/romatlas-batch job. Later phases must stop only PIDs they started.
- Round 1 disassembly accepted at 100.00% classified. Next phase: round 1 commentary (state: started).

# Round 1: commentary

- Input checkpoint: round-1-disassembly. Output checkpoint: generated/round-1-commentary; the map is unchanged.
- Scope: all 1,382 regions named and commented; no address-derived names remain.
- Verification: commented source rebuilds byte-identical ([report](round-1-commentary-verification.json)); input ROM hash unchanged; reading copy refreshed.
- Review: every region and unit marked reviewed; final editorial audit pending by design.
- L04 has a static answer, not yet confirmed in play.
- Ready for redirect: yes. Questions are in [handoff-round-1-commentary.md](handoff-round-1-commentary.md).
- Round 1 commentary accepted after sampling source. Next phase: round 1 redirect (state: started).

# Round 1: redirect

- Attempt r1-a. Input: round-1-disassembly map, round-1-commentary source. No output map; checkpoints unchanged.
- Added: L07-L13, all ready. Updated: L04 verified, L02 rechecked, L03 still blocked.
- Gameplay: G17 closed through G18-G25.
- Outcome: 37 boundary corrections with exact ranges, plus label and comment corrections. No unknown bytes.
- Handoff: [handoff-round-1-redirect.md](handoff-round-1-redirect.md). Record: [redirect/r1-a/result.md](redirect/r1-a/result.md).
- Next: corrective disassembly, then commentary. No further redirect round recommended.
- Coordinator: round 1 redirect accepted; rejection review inspected and found sound (residuals are semantics/reachability, not classification). Next: round 2 disassembly, corrective (state: started).

# Round 2: disassembly (corrective)

- Input: round-1-disassembly. Output checkpoint: round-2-disassembly (maps/round-2-disassembly.json, generated/round-2-disassembly).
- Verification: map valid, rebuild byte-identical ([report](round-2-disassembly-verification.json)); input ROM hash unchanged. analysis/state.json and maps/current.json equal the checkpoint map.

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

| Area | Code | Data/Text | Padding | Image | Classified | Unknown |
|---|---|---|---|---|---|---|
| header | 0 | 16 | 0 | 0 | 16 | 0 |
| PRG 00 | 0 | 7634 | 558 | 0 | 8192 | 0 |
| PRG 01 | 0 | 7420 | 772 | 0 | 8192 | 0 |
| PRG 02 | 0 | 7584 | 608 | 0 | 8192 | 0 |
| PRG 03 | 0 | 7344 | 848 | 0 | 8192 | 0 |
| PRG 04 | 0 | 8192 | 0 | 0 | 8192 | 0 |
| PRG 05 | 4903 | 1739 | 1550 | 0 | 8192 | 0 |
| PRG 06 | 1890 | 5685 | 617 | 0 | 8192 | 0 |
| PRG 07 | 1689 | 6287 | 216 | 0 | 8192 | 0 |
| PRG 08 | 1705 | 5524 | 963 | 0 | 8192 | 0 |
| PRG 09 | 1815 | 5380 | 997 | 0 | 8192 | 0 |
| PRG 0A | 1876 | 5714 | 602 | 0 | 8192 | 0 |
| PRG 0B | 3175 | 4447 | 570 | 0 | 8192 | 0 |
| PRG 0C | 2251 | 5863 | 78 | 0 | 8192 | 0 |
| PRG 0D | 2800 | 5037 | 355 | 0 | 8192 | 0 |
| PRG 0E | 6841 | 1351 | 0 | 0 | 8192 | 0 |
| PRG 0F | 5739 | 2422 | 31 | 0 | 8192 | 0 |
| CHR 00-3F | 0 | 0 | 0 | 65536 | 65536 | 0 |

- Leads: L07-L13 verified and applied, none rejected. 37 regions replaced 37 over 10,776 bytes; 6 labels changed. Evidence amended for L08 and L09 ([leads.json](leads.json)).
- The bank 3 fill moved 800 bytes from data to padding. No code region changed.
- Gameplay: 7-set hockey match end reached with a patched score (G26). Nothing else was replayed.
- Toolkit: [toolkit-issues.md](toolkit-issues.md), no new findings, none blocking.
- Handoff: [handoff-round-2-disassembly.md](handoff-round-2-disassembly.md). Next: round 2 commentary, not started.
- Coordinator: round 2 disassembly accepted. Next: round 2 commentary (state: started).

# Round 2: commentary

- Input: round-2-disassembly map, unchanged. Output: generated/round-2-commentary (copy of commentary/source). Round 1 commentary and name files kept in analysis/round-1/.
- Applied: the 14 redirect corrections and the round 2 disassembly amendments, also where other routines use those tables.
- Read-through of all code banks: about 30 comments, names or symbols that disagreed with the code were corrected. 56 of the 141 uncommented code labels now have a comment; the other 85 are vectors, one-line stubs and sprite hiding.
- Verification: commented source rebuilds byte-identical ([report](round-2-commentary-verification.json)); input ROM hash unchanged; reading copy refreshed.
- Review: 1,382 regions and 1,425 units reviewed, editorial audit recorded, toolkit audit passes.
- Toolkit: no new findings.
- Handoff: [handoff-round-2-commentary.md](handoff-round-2-commentary.md). No further redirect recommended. Archive not run.

# Terminal handoff
- Coordinator: round 2 commentary accepted; verify and audit rerun successfully. Whole-ROM classification complete at 100.00%, 0 bytes unknown.
- No further redirect: no unknown bytes and no ready leads. See [handoff-final.md](handoff-final.md). archive-options.json written; archive not run.
