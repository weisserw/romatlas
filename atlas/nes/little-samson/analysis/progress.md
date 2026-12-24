# Disassembly progress

## Coordinator state
- Round: 2
- Current phase: TERMINAL HANDOFF, whole ROM classified and final audit passed (2026-12-24)
- Input checkpoint: pass-004 (maps/pass-004.json, generated/pass-004)
- Phase handoffs: analysis/handoffs/round-NN-<phase>.md

| Round | Phase | In | Out | Classified | Outcome |
|---|---|---|---|---|---|
| 1 | disassembly | - | pass-003 | 100.00% (0 unknown) | finished; coordinator re-checked map: contiguous, no overlap |
| 1 | commentary | pass-003 | commentary/source, verified byte-identical | 100.00% | finished; coordinator sampled source quality; produced CM-001..003; `audit` deferred to final acceptance |
| 1 | redirect | pass-003 + commentary | analysis/redirect/r1a, 15 proposals | 100.00% (map unchanged) | finished by worker; no code/data decision failed; rejection review accepted by coordinator |
| 2 | disassembly | pass-003 + ready leads | pass-004, verified byte-identical | 100.00% (0 unknown) | finished; 8 map proposals applied, 70 regions differ, no kind change |
| 2 | commentary + final audit | pass-004 | commentary/source, verified byte-identical | 100.00% (0 unknown) | finished; coordinator re-ran verify and audit, both ok |

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

No second redirect was run: no byte is unknown, every CM and RD lead is verified, round 2 produced no new lead, and the round 1 rejection review was accepted and its premises are unchanged.
Classified is not the same as understood or executed: open meanings are in `commentary/uncertainties.md`, inferred decisions in `analysis/investigation.md`.
Game record in `archive-options.json`: release year 1992 from the title screen and public listings; the month is disputed (October or November) and omitted. Archive not run.

## Commentary worker state (round 2)
- 2026-12-24: finished. Handoff `analysis/handoffs/round-02-commentary.md`. All leads in `analysis/leads.json` are verified.
- `archive-options.json` lists the documents; its `game` object was added by the coordinator.

## Disassembly worker state (round 2)
- 2026-12-24: finished. All eight map proposals (CM-001 to CM-003, RD-001 to RD-005) checked and applied. **pass-004** verified byte-identical (= analysis/state.json, maps/current.json). Handoff: `analysis/handoffs/round-02-disassembly.md`.
- Changes are in `analysis/tools/model.py` and `build_map.py`; id 3182 is retired there, so all other region ids are stable.
- `analysis/observed.json` now includes the redirect round's 244 opcode starts (scenario names end in `-artificial-entry`).
- Scratch: removed `boot.snap` and `newmap.json`. Kept `attract.snap`, `m1.snap`, `st_15.snap`, `st_1A.snap` because the recipes in `scenarios.json` load them.
- Next: commentary pass.

## Redirect worker state (round 1)
- 2026-12-24: attempt r1a finished. Handoff `analysis/handoffs/round-01-redirect.md`, proposals CM-001 to CM-003 and RD-001 to RD-012 in `analysis/leads.json`. Next: apply them in a short disassembly pass and a commentary pass, then final acceptance.

## Disassembly worker state (round 1)
- 2026-12-23: baseline done (maps/baseline.json, byte-identical). Game: Little Samson (US, Taito 1992).
- Tools: analysis/tools/drv.py (RPC, snapshots, sampled tracing, goto stage), m65.py (decoder), trace_static.py + roots.json (bank-aware static tracer, 72 KB code, 0 conflicts), gaps.py (unvisited list), cmp.py (static vs observed), tour.py (stage tour).
- analysis/observed.json = merged observed opcode fetches with bank context (local evidence).
- Stage tour runs in background -> analysis/scratch/tour.log.
- Next: data formats, build map (analysis/tools/build_map.py), bosses/ending.
- Batch 1 done: analysis/tools/build_map.py --apply -> state.json + maps/current.json; checkpoint pass-001 verified byte-identical, 0 unknown bytes (roles still being cross-checked against observed fetch/read evidence).
- Next: boss kills via $0510,X bit0 poke, ending (stage $15 exit -> $D953; easy ending $D7A4), read-evidence cross-check, final checkpoint, handoff.
- Batch 2 done: endings, passwords, read sampling, names; pass-002 verified byte-identical.
- Batch 3 done: 97 mislabelled bytes in banks 28/30 re-examined; **pass-003** verified byte-identical and is the output checkpoint (= analysis/state.json, maps/current.json). Phase finished.
- Snapshots pruned from analysis/scratch; `tour.py`, `boss.py`, `ending.py` and `password.py` regenerate them.

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

The line and the table below were recounted for pass-004; every per-bank count equals pass-003.

Execution coverage is separate: 13,005 opcode starts observed, the rest of the code is static. The commentary still follows pass-003.

| Bank | Code | Data | Image | Unknown |
|---|---|---|---|---|
| header | 0 | 16 | 0 | 0 |
| PRG 00 | 0 | 8192 | 0 | 0 |
| PRG 01 | 0 | 8192 | 0 | 0 |
| PRG 02 | 0 | 8192 | 0 | 0 |
| PRG 03 | 0 | 8192 | 0 | 0 |
| PRG 04 | 0 | 8192 | 0 | 0 |
| PRG 05 | 0 | 8192 | 0 | 0 |
| PRG 06 | 0 | 8192 | 0 | 0 |
| PRG 07 | 0 | 8192 | 0 | 0 |
| PRG 08 | 0 | 8192 | 0 | 0 |
| PRG 09 | 971 | 7221 | 0 | 0 |
| PRG 10 | 0 | 8192 | 0 | 0 |
| PRG 11 | 0 | 8192 | 0 | 0 |
| PRG 12 | 0 | 8192 | 0 | 0 |
| PRG 13 | 5927 | 2265 | 0 | 0 |
| PRG 14 | 2472 | 5720 | 0 | 0 |
| PRG 15 | 16 | 8176 | 0 | 0 |
| PRG 16 | 2420 | 5772 | 0 | 0 |
| PRG 17 | 1296 | 6896 | 0 | 0 |
| PRG 18 | 383 | 7809 | 0 | 0 |
| PRG 19 | 7038 | 1154 | 0 | 0 |
| PRG 20 | 1249 | 6943 | 0 | 0 |
| PRG 21 | 0 | 8192 | 0 | 0 |
| PRG 22 | 7081 | 1111 | 0 | 0 |
| PRG 23 | 6526 | 1666 | 0 | 0 |
| PRG 24 | 4595 | 3597 | 0 | 0 |
| PRG 25 | 2260 | 5932 | 0 | 0 |
| PRG 26 | 6859 | 1333 | 0 | 0 |
| PRG 27 | 7469 | 723 | 0 | 0 |
| PRG 28 | 5954 | 2238 | 0 | 0 |
| PRG 29 | 1072 | 7120 | 0 | 0 |
| PRG 30 | 7607 | 585 | 0 | 0 |
| PRG 31 | 5977 | 2215 | 0 | 0 |
| CHR | 0 | 0 | 131072 | 0 |
| Total | 77172 | 184988 | 131072 | 0 |
