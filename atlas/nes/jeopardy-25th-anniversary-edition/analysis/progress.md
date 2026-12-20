# Disassembly progress

Workspace initialized. Baseline verified byte-identical ([report](baseline-verification.json)).

## Round 1 - disassembly (2026-12-20), checkpoint pass-001

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

| Bank | Code | Data | Text | Image | Padding | Unknown | Instructions: static / fetched naturally / fetched incl. patched RAM |
|---|---:|---:|---:|---:|---:|---:|---|
| header | 0 | 16 | 0 | 0 | 0 | 0 | - |
| 0 | 12672 | 4078 | 2843 | 12928 | 247 | 0 | 5964 / 1555 / 2348 |
| 1 | 2040 | 1400 | 22142 | 6929 | 257 | 0 | 970 / 442 / 593 |
| 2 | 507 | 441 | 31521 | 0 | 299 | 0 | 249 / 0 / 0 |
| 3 | 1944 | 2656 | 27859 | 0 | 309 | 0 | 890 / 390 / 400 |

- Map: 774 regions; `analysis/state.json`, `maps/current.json`, `maps/pass-001.json`. `map.validate` ok, unknown list empty, rebuild byte-identical.
- Code: 306 regions, 93 marked Observed (every instruction fetched, some only in patched-RAM runs; each region's evidence gives both counts), 213 Static. Execution coverage is separate from classification: 3341 of 8073 static instructions (41%) were fetched under trace.
- Structural coverage is closed for this round. Semantic commentary and reachability questions remain: see [investigation.md](investigation.md) and [handoff](round-1-disassembly-handoff.md).
- Toolkit findings: [toolkit-issues.md](toolkit-issues.md) (1 confirmed bug, 1 missing feature, no blockers).

## Round 1 - commentary (2026-12-20), checkpoint pass-001

- Complete: all 306 code regions have purpose comments and all ROM, RAM and register operands are symbolic. Byte-identical; `commentary.py audit` passes (774 regions, 847 units).
- Several phase-1 labels were contradicted by the code. They are listed for redirect in the [commentary handoff](round-1-commentary-handoff.md); the maps were not changed.
- Gap checker: `analysis/tools/check_commentary.py`. One new toolkit issue, TI-3.

## Round 1 - redirect (2026-12-20), input checkpoint pass-001

- Complete. L2 and L4 verified; L1, L3 and L5 closed. Ready: L6 (map labels and comments) and L7 (commentary corrections).
- Classification unchanged at 100.00% (131088 / 131088 bytes classified; 0 bytes unknown). No misclassified byte found.
- Instructions fetched under trace: 4352 of 8073 (3943 in normal play). Bank 2: 204 of 249, previously 0.
- See the [handoff](round-1-redirect-handoff.md).

## Round 2 - disassembly (2026-12-20), checkpoint pass-002

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

- Lead L6 verified: all 433 label and role proposals applied, 425 as proposed and 8 with amended comments. None rejected. See the [review record](round-2-label-review.json).
- Per-bank byte counts are unchanged from round 1. Every byte is covered once; region IDs, kinds and boundaries equal `pass-001`.
- All 306 code regions have a role comment. Labels are unique; only the 17 padding regions have none.
- Code regions: 114 Observed (21 new: 15 in normal play, 6 only with patched RAM), 192 Static. Fetch counts in the evidence text were refreshed for 72 regions from saved coverage.
- Execution coverage, separate from classification: 4352 of 8073 instructions fetched, 3943 of them in normal play. No new emulator runs.
- `pass-002` rebuilds byte-identical. No new toolkit issue; see [toolkit-issues.md](toolkit-issues.md).
- Next: L7, commentary corrections. See the [handoff](round-2-disassembly-handoff.md).

## Round 2 - commentary (2026-12-20), input checkpoint pass-002

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown). This phase does not change it.

- Complete: 774 regions and 847 units reviewed. Byte-identical; `commentary.py audit` passes. The previous commentary is kept in `analysis/round-1/commentary/`.
- Lead L7 verified: all 16 corrections and two amendments applied. Every map label is now in the source.
- Split ROM pointers written as numbers: 12 before, 0 now. Numeric immediates: 1,449 before, 791 now, of which 146 have a comment.
- No new lead and no new toolkit issue. See the [handoff](round-2-commentary-handoff.md).

## Round 2 - redirect (2026-12-20), input checkpoint pass-002

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown). This phase does not change it.

- Complete. The closures of L1, L3 and L5 stand. Ready: L8, 30 name and comment corrections (16 errors, 14 explanations).
- Five regions need new labels in both the map and the source. No misclassified byte found.
- See the [handoff](round-2-redirect-handoff.md).

## Round 3 - disassembly (2026-12-20), checkpoint pass-003

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

- Map part of lead L8 done: 30 corrections checked, 26 accepted as proposed, 4 amended, 0 rejected. Five labels and 35 region comments changed.
- Every byte is covered once; region IDs, kinds and boundaries equal `pass-002`. Labels are unique and all 306 code regions have a role.
- `pass-003` rebuilds byte-identical. No new emulator runs and no new toolkit issue.
- Next: the source part of L8, in commentary. See the [handoff](round-3-disassembly-handoff.md).

## Round 3 - commentary (2026-12-20), input checkpoint pass-003

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown). This phase does not change it.

- Complete: 774 regions and 847 units reviewed. Byte-identical; `commentary.py audit` passes. The previous commentary is kept in `analysis/round-2/commentary/`.
- Lead L8 verified: all 30 corrections applied, with the four amendments. Map and source labels agree.
- 53 data parts that had only a label now have a specific note. The other 202 are clear from their name and group comment.
- An in-memory archive recipe from a fresh baseline restored the exact source. No new lead and no new toolkit issue. See the [handoff](round-3-commentary-handoff.md).

## Coordinator log
- Round 1 — phase disassembly: started (fresh worker). Input checkpoint: none (baseline to be created).
- Round 1 — disassembly: COMPLETE. Output checkpoint pass-001 (byte-identical). ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown); coordinator independently checked exact single coverage of all bytes. Handoff: analysis/round-1-disassembly-handoff.md. Leads produced: L1-L5.
- Round 1 — phase commentary: started (fresh worker). Input checkpoint: pass-001.
- Round 1 — commentary: COMPLETE. 774 regions / 847 units, verify byte-identical, audit passes; coordinator re-ran audit and sampled source quality. Handoff: analysis/round-1-commentary-handoff.md. Classification unchanged at 100.00%.
- Round 1 — phase redirect: started (fresh worker). Input: pass-001 + commentary/source.
- Round 1 — redirect: COMPLETE. L1-L5 closed; L6 (433 map label/role proposals, no byte-type change) and L7 (16 commentary corrections) ready. Handoff: analysis/round-1-redirect-handoff.md. Coordinator read its rejection review.
- Round 2 — phase disassembly: started (fresh worker), consuming L6. Input checkpoint: pass-001.
- Round 2 — disassembly: COMPLETE. Output checkpoint pass-002 (byte-identical). ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown). L6 verified (433 applied, 8 amended). Handoff: analysis/round-2-disassembly-handoff.md.
- Round 2 — phase commentary: started (fresh worker), consuming L7. Input checkpoint: pass-002.
- Round 2 — commentary: COMPLETE on pass-002. L7 verified, audit passes, reading copy refreshed. Handoff: analysis/round-2-commentary-handoff.md.
- Round 2 — phase redirect: started (fresh worker), closing review. Input: pass-002 + commentary/source.
- Round 2 — redirect: COMPLETE. Lead L8 ready (30 name/comment corrections: 16 errors, 14 explanations; 5 region renames). No byte type in doubt. Handoff: analysis/round-2-redirect-handoff.md.
- Round 3 — phase disassembly: started (fresh worker), consuming the map part of L8. Input checkpoint: pass-002.
- Round 3 — disassembly: COMPLETE. Output checkpoint pass-003 (byte-identical). ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown). L8 map part applied (5 labels, 35 comments). Handoff: analysis/round-3-disassembly-handoff.md.
- Round 3 — phase commentary: started (fresh worker), consuming the source part of L8. Input checkpoint: pass-003.
- Round 3 — commentary: COMPLETE on pass-003. L8 verified, audit passes. Handoff: analysis/round-3-commentary-handoff.md.
- Round 3 — redirect: NOT RUN, by decision. No ready lead, no unknown bytes, and the round 2 closing review (analysis/round-2-redirect-handoff.md) remains sound: rounds since then changed names and comments only. The coordinator read both rejection reviews; they concern the purpose of unused items, not any byte's type.
- TERMINAL HANDOFF: whole-ROM classification complete. ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown). Final checkpoint pass-003; commentary audit passes (774 regions, 847 units); fresh rebuild byte-identical; in-memory archive recipe succeeds; input ROM unchanged. archive-options.json written; archive not executed.
- Execution coverage (separate): 4352 of 8073 instructions fetched, 3943 in natural play.
