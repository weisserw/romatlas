# Disassembly progress

Current state: round 3 finished (fallback and commentary), checkpoint pass-003. No phase is pending. Current handoff: [terminal-round-3.md](handoffs/terminal-round-3.md).
ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).
131086 bytes are classified by evidence. The other 2 are a user-authorized fallback, not proven.
The two fallback bytes are file 82480 (5:8220) and 126845 (7:EF6D). See [round-3-disassembly.md](handoffs/round-3-disassembly.md).
[terminal.md](handoffs/terminal.md) describes the earlier stop at pass-002, before the user authorized the fallback.

## Round 1 / disassembly (finished, incomplete)

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

The percentage is rounded (99.9985%). The ROM is **not** complete: file offsets 82480 (5:8220) and 126845 (7:EF6D) remain unknown.

- Checkpoint in: none. Baseline: maps/baseline.json, generated/baseline (byte-identical).
- Checkpoint out: **pass-001** - maps/pass-001.json, generated/pass-001, analysis/pass-001-verification.json. map.validate ok, byte_identical true.
  Map SHA-256 55bbb69da5c21861ce986974c056caf0f2179a977a966896b97558a7ed1b200b. maps/current.json and analysis/state.json are the same map (1126 regions).

| Bank (16 KiB) | Code | Data | Unknown |
|---|---|---|---|
| header | 0 | 16 | 0 |
| 0 | 562 | 15822 | 0 |
| 1 | 961 | 15423 | 0 |
| 2 | 129 | 16255 | 0 |
| 3 | 1811 | 14573 | 0 |
| 4 | 238 | 16146 | 0 |
| 5 | 11359 | 5024 | 1 |
| 6 | 10674 | 5710 | 0 |
| 7 (fixed) | 11752 | 4631 | 1 |
| total | 37486 | 93600 | 2 |

Execution coverage is a separate metric. Of 16977 statically decoded instructions:
- 9275 were fetched in sampled toolkit traces, 2 of every 48 frames during play (evidence/observed-coverage.json).
- 16418 were executed in the auxiliary emulator (evidence/aux-coverage.pkl).
- Every fetch in both sets falls on a statically decoded instruction start. No executed address was classified as data.
- Most stage visits used RAM patches, so they show execution in an artificial state, not natural reachability.

Provenance: only code regions whose every instruction was fetched in the toolkit are marked Observed (6568 bytes). Everything else is Static.
Code entries with no known caller (EE03, EE0A, EE6D, EF41, EF55, EF59, EF6E, F4E8, DDAA, E430, 5:ABED/ABF1/ABF9) are Static. They join live code or mirror a live sibling; reachability is not claimed.

Lead outcomes: R1-L1 and R1-L2 (the two unknown bytes) are unresolved. There were no incoming leads.
Commentary review: none. 31 routine and 19 data labels exist; everything else is unlabelled.
Toolkit issues: 1 confirmed bug (TI-2), 1 missing feature (TI-1), no blockers. See [toolkit-issues.md](toolkit-issues.md).

Rebuild the map: from analysis/tools, `gcc -O2 -w -shared -fPIC -o ../../scratch/emu.so emu.c`, reset analysis/state.json to the baseline map, then run `python3 annotate.py`.

## Round 1 / commentary (finished)

- Input: the pass-001 map, unchanged. ROM classification is unchanged: 131086 / 131088 bytes, 2 unknown.
- commentary/source covers the header and banks 0-7 with names and comments. Remaining ranges: none.
- Toolkit verify: byte_identical true (commentary/verification.json). Reading copy refreshed. Final audit not run; editorial_audit is pending.
- gameplay.md corrected: B fires, A uses the power meter.
- Details: [round-1-commentary.md](handoffs/round-1-commentary.md), commentary/progress.md, commentary/uncertainties.md.

## Round 1 / redirect (finished)

- Input: pass-001. ROM, map, state, commentary source and toolkit are unchanged: 131086 / 131088 bytes classified, 2 unknown.
- Proposed: 2 bytes, 5:8220 and 7:EF6D, as code (R1-L1, R1-L2). Accepted so far: 0.
- Optional: split composite tables (R1-L3).
- New visits: stage 1 boss, all stages in loops 2 and 3, endings of loops 1-3. All in the auxiliary emulator with patched state.
- No new toolkit issues. Details: [round-1-redirect.md](handoffs/round-1-redirect.md).

## Round 2 / disassembly (finished, incomplete)

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

The percentage is rounded (99.9985%). File offsets 82480 (5:8220) and 126845 (7:EF6D) remain unknown, so the ROM is **not** complete.

- Checkpoint in: pass-001. Checkpoint out: **pass-002** - maps/pass-002.json, generated/pass-002, analysis/pass-002-verification.json. map.validate ok, byte_identical true.
  Map SHA-256 1ff4ec8f1e926074346f2fbcedd5723b23ebbcea165f8db32eb06d21340ce341; maps/current.json and analysis/state.json are the same map (1281 regions).
- Code, data and unknown counts per bank are the same as in round 1 (table above).
- R1-L1, R1-L2: rejected. R1-L3: verified, all 217 parts applied. Labels: 50 -> 259.
- Spot check: no misclassification found. No gameplay was run; execution coverage is unchanged.
- No new toolkit issues; two from round 1 stand: [toolkit-issues.md](toolkit-issues.md).
- Rebuild the map: the round 1 recipe gives pass-001; then run `python3 split_tables.py apply` from analysis/tools.
- Details: [round-2-disassembly.md](handoffs/round-2-disassembly.md).

## Round 2 / commentary (finished)

- Input: pass-002, unchanged. ROM classification is unchanged: 131086 / 131088 bytes, 2 unknown.
- Fresh baseline prepared from pass-002; round 1 commentary kept in analysis/round-1/commentary.
- commentary/source covers the header and banks 0-7. Remaining ranges: none. Review: 1283 / 1283 entries.
- Toolkit verify: byte_identical true. Reading copy refreshed. Final audit not run; editorial_audit is pending.
- Details: [round-2-commentary.md](handoffs/round-2-commentary.md), commentary/progress.md, commentary/uncertainties.md.

## Round 2 / redirect (finished)

- Input: pass-002. ROM, map, state, commentary source and toolkit are unchanged: 131086 / 131088 bytes classified, 2 unknown (file 82480 and 126845).
- R2-A1: rejection review of both bytes. Neither code nor generic data is supported well enough; both stay unknown. Proposed: 0 bytes.
- R2-A2: two-player run confirms that only player 1's missile counts towards the firepower rank (7:C3C3).
- Every milestone in scenarios.json is visited. No ready leads. No new toolkit issues.
- Details: [round-2-redirect.md](handoffs/round-2-redirect.md).

## Final editorial acceptance (finished)

- Input: pass-002. ROM, map, state, commentary baseline and toolkit unchanged: 131086 / 131088 bytes classified, 2 unknown (file 82480 and 126845).
- Whole commentary read against the code; about 107 findings corrected. Redirect round 2 corrections applied.
- Toolkit verify and audit: ok, byte_identical true, 1283 regions, 1412 units, editorial_audit reviewed.
- Details: [final-editorial.md](handoffs/final-editorial.md), commentary/editorial-audit.md.

## Round 3 / user-authorized fallback, disassembly (finished)

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).
131086 bytes are classified by evidence. The other 2 are a user-authorized fallback, not proven.

- Checkpoint in: pass-002. Checkpoint out: **pass-003** - maps/pass-003.json, generated/pass-003, analysis/pass-003-verification.json. map.validate ok, byte_identical true.
  Map SHA-256 c0512b7f474335256773b2e9089c23385b3f60770dc507e6562b7714d4bc5d39; maps/current.json and analysis/state.json are the same map (1283 regions).
- Input unknown complement, recomputed: [[82480,1],[126845,1]], as the user stated.
- Changed ranges: file 82480 length 1 (5:8220) and file 126845 length 1 (7:EF6D). Both are now generic Data, meaning unknown, provenance Manual, confidence 0.1. All other regions are unchanged.
- Prior ambiguity: each byte is an unreferenced $60 between two routines. RTS is the likeliest reading, but code versus data is unproven. The round 2 rejections still stand.
- Authorization: the user allowed these two bytes, and no others, to be annotated without structural proof. See [round-3-fallback-brief.md](handoffs/round-3-fallback-brief.md).
- No gameplay or research was done; execution coverage is unchanged. No new toolkit issues.
- Rebuild the map: `python3 fallback_residuals.py` from analysis/tools. It loads maps/pass-002.json and overwrites analysis/state.json and maps/current.json.
- Next phase: commentary. Details: [round-3-disassembly.md](handoffs/round-3-disassembly.md).

| Bank (16 KiB) | Code | Data by evidence | Data by fallback | Unknown |
|---|---|---|---|---|
| header | 0 | 16 | 0 | 0 |
| 0 | 562 | 15822 | 0 | 0 |
| 1 | 961 | 15423 | 0 | 0 |
| 2 | 129 | 16255 | 0 | 0 |
| 3 | 1811 | 14573 | 0 | 0 |
| 4 | 238 | 16146 | 0 | 0 |
| 5 | 11359 | 5024 | 1 | 0 |
| 6 | 10674 | 5710 | 0 | 0 |
| 7 (fixed) | 11752 | 4631 | 1 | 0 |
| total | 37486 | 93600 | 2 | 0 |

## Round 3 / commentary (finished)

- Input: pass-003, unchanged: 131086 bytes classified by evidence, 2 by user-authorized fallback, 0 unknown.
- Fresh baseline prepared from pass-003; round 2 commentary kept in analysis/round-2/commentary.
- The two fallback bytes have neutral names. 299 routines were read again and 21 places corrected.
- Review: 1283 / 1283 entries, 1412 units. Toolkit verify and audit: ok, byte_identical true. Archive recipe tried without archiving: exact.
- Details: [round-3-commentary.md](handoffs/round-3-commentary.md), commentary/editorial-audit.md.
