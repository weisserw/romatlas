# Disassembly progress

## Round 1, phase disassembly: complete (ROM incomplete, 3 bytes unknown)
- Game: Hollywood Squares (NES, USA, 1989).
- Input checkpoint: none (fresh workspace). Baseline: maps/baseline.json, verified.
- Output checkpoint: pass-002 (maps/pass-002.json, generated/pass-002, analysis/pass-002-verification.json). pass-001 is the same map before two label changes.
- Verification: map.validate ok; rebuild byte-identical; input/game.nes hash unchanged.

ROM classification: 100.00% (131085 / 131088 bytes classified; 3 bytes unknown).

The percentage rounds up; the ROM is not complete while 3 bytes remain unknown.

| Area | Code | Data | Text | Image | Padding | Unknown | Total |
|---|---|---|---|---|---|---|---|
| Header | 0 | 16 | 0 | 0 | 0 | 0 | 16 |
| Bank 0 | 0 | 0 | 16204 | 0 | 180 | 0 | 16384 |
| Bank 1 | 0 | 0 | 16081 | 0 | 303 | 0 | 16384 |
| Bank 2 | 0 | 0 | 16350 | 0 | 34 | 0 | 16384 |
| Bank 3 | 0 | 0 | 16287 | 0 | 97 | 0 | 16384 |
| Bank 4 | 0 | 0 | 15680 | 0 | 704 | 0 | 16384 |
| Bank 5 | 733 | 3938 | 0 | 11584 | 129 | 0 | 16384 |
| Bank 6 | 445 | 2441 | 0 | 13072 | 426 | 0 | 16384 |
| Bank 7 | 11743 | 1800 | 1544 | 0 | 1294 | 3 | 16384 |

Banks are 16 KiB. Map: 1105 regions. Execution coverage is separate: 5320 / 6155 decoded instructions fetched, mostly in RAM-patched scenarios.

- Leads: R1-L1 (ready), file 115292-115294 = bank 7 $C24C-$C24E.
- Evidence: analysis/investigation.md, region evidence fields, analysis/coverage/. Scenarios: analysis/scenarios.json. Gameplay: analysis/gameplay.md.
- Toolkit: analysis/toolkit-issues.md (TK-001 confirmed bug, TK-002 missing feature; neither blocks).
- scratch/ still holds disposable trace output; its cleanup was blocked by the session's permission check.
- Commentary has not been done; labels are first-pass names.

## Round 1, phase commentary: complete for the current source (ROM still incomplete, 3 bytes unknown)
- Input checkpoint: pass-002. Output: the same map; no classification changed. Commented source: commentary/source/, reading copy commentary/reading-after.asm.
- Verification: commentary.py verify is byte-identical; naming check clean; input/game.nes, maps/current.json and analysis/state.json unchanged.
- Scope: 1106 / 1106 inventory entries reviewed with 282 code units. Method and limits: commentary/progress.md. editorial_audit stays pending.
- Leads: R1-L1 unchanged (ready). R1-L2 new: label and evidence wording only, no structural error found.
- Correction to earlier notes: $8D is the car the key fits and $8E the cars already tried, not keys.

## Round 1, phase redirect: complete (ROM still incomplete, 3 bytes unknown)
- Attempt: analysis/redirect/round-1-redirect-01/. Input checkpoint pass-002; map, state, source and ROM unchanged.
- R1-L1: unresolved and now blocked. Code is the more likely reading, but decode and fit are the only positive evidence. No classification proposed.
- R1-L2: ready, 18 regions, labels and evidence text only, zero bytes.
- No role or boundary error found in regions without a known consumer.
- Scenarios: the old tie-break run did not answer the tie-break question. Both outcomes are now visited.
- ROM classification: 131085 / 131088 bytes. Terminal for classification unless the coordinator disagrees with the R1-L1 review.

## Coordinator decision after round 1 redirect
- Rejection review (analysis/redirect/round-1-redirect-01/results.md) inspected and accepted: R1-L1 stays unknown. The "RARE" signature shows that an exact fit after a JMP does not separate code from data, and decoding alone is insufficient under evidence-policy.md. No further in-ROM test is known. Reuse this review while its premises are unchanged.
- R1-L2 is ready and useful (misleading labels/evidence in the map), so round 2 runs: disassembly (apply R1-L2), commentary (carry over), then final audit.
- Current phase: round 2 disassembly, input checkpoint pass-002.

## Round 2, phase disassembly: complete (ROM still incomplete, 3 bytes unknown)
- Input checkpoint: pass-002. Output checkpoint: pass-003 (maps/pass-003.json, generated/pass-003, analysis/pass-003-verification.json), map sha256 f2cd7ac154d11c4afa1e2e2a323f5d031c0bb1aaf4e13d6c191748cdebea3e27.
- Verification: map.validate ok; rebuild byte-identical; maps/current.json, analysis/state.json and maps/pass-003.json have the same hash; input/game.nes and commentary/ unchanged.
- Structural diff (analysis/round-2/map_diff.py, output map-diff.txt): 1105 regions before and after, 18 changed, 17 labels and 4 evidence texts. No other field differs.

ROM classification: 100.00% (131085 / 131088 bytes classified; 3 bytes unknown).

The percentage rounds up; the ROM is not complete while 3 bytes remain unknown. Per-bank counts, recomputed from the internal map, equal round 1:

| Area | Code | Data | Text | Image | Padding | Unknown | Total |
|---|---|---|---|---|---|---|---|
| Header | 0 | 16 | 0 | 0 | 0 | 0 | 16 |
| Bank 0 | 0 | 0 | 16204 | 0 | 180 | 0 | 16384 |
| Bank 1 | 0 | 0 | 16081 | 0 | 303 | 0 | 16384 |
| Bank 2 | 0 | 0 | 16350 | 0 | 34 | 0 | 16384 |
| Bank 3 | 0 | 0 | 16287 | 0 | 97 | 0 | 16384 |
| Bank 4 | 0 | 0 | 15680 | 0 | 704 | 0 | 16384 |
| Bank 5 | 733 | 3938 | 0 | 11584 | 129 | 0 | 16384 |
| Bank 6 | 445 | 2441 | 0 | 13072 | 426 | 0 | 16384 |
| Bank 7 | 11743 | 1800 | 1544 | 0 | 1294 | 3 | 16384 |

- R1-L2: verified and applied. All 18 items hold; one clause of the proposed Spr_Blank evidence was wrong and was corrected (see analysis/investigation.md).
- R1-L1: unchanged, unknown; the accepted rejection review was reused and no experiment was repeated.
- Gameplay: none run. All milestones in analysis/scenarios.json are visited. Execution coverage unchanged.
- Toolkit: no new findings; TK-001 and TK-002 stand in analysis/toolkit-issues.md.
- commentary/ still corresponds to pass-002 and needs a carry-over.

## Round 2, phase commentary: complete, final editorial audit done (ROM still incomplete, 3 bytes unknown)
- Input checkpoint: pass-003; no classification changed. The pass-002 commentary is preserved in analysis/round-1/.
- Carry-over: 1106 / 1106 entries and 282 code units, the 18 changed regions rechecked by hand.
- Audit: banks 5, 6, 7 and defs.inc read in full, 39 quiz records sampled. Findings and fixes: commentary/editorial-audit.md.
- Verification: commentary.py audit and verify are byte-identical; input/game.nes, maps/current.json and analysis/state.json unchanged.
- No new structural leads. R1-L1 stays blocked under its accepted review.

ROM classification: 100.00% (131085 / 131088 bytes classified; 3 bytes unknown).

## Coordinator terminal handoff
Workflow terminated as justified terminal incomplete; see analysis/handoffs/final.md. No redirect was rerun: the accepted R1-L1 review stands on unchanged premises and no new lead exists. archive-options.json is written; nothing was archived, published or deleted.

## Round 3, coordinator start: user-authorized residual fallback
- Resumed from pass-003. Exact unknown complement recomputed from maps/current.json: [[115292,3]], matching the user's request (under the 10-byte limit).
- User authorization: a batch exception to structural proof, for these bytes only. They become generic Data, unknown meaning, Manual provenance. This is a fallback, not proven classification; the accepted R1-L1 review (code more likely, unproven) stands as historical evidence.
- Current phase: round 3 disassembly (apply the exception, checkpoint pass-004). Next: round 3 commentary and final audit. No redirect research is to be resumed.

## Round 3, phase disassembly: complete (0 bytes unknown, 3 of them by user-authorized fallback)
- Input checkpoint: pass-003, map sha256 f2cd7ac154d11c4afa1e2e2a323f5d031c0bb1aaf4e13d6c191748cdebea3e27. Output checkpoint: pass-004 (maps/pass-004.json, generated/pass-004, analysis/pass-004-verification.json), map sha256 732b9ca9d8ecd356767e4cb0fe75faeac7bf87f1578b9cb620386c4c9350a11d.
- Range: file offset 115292, length 3 (bank 7 $C24C-$C24E, `4C 00 58`). It was the exact unknown complement before the edit.
- Change: one new region, id 1106, Data, Manual provenance, confidence 0.3, no label, meaning unknown.
- Authorization: the user allowed a batch exception to structural proof for these bytes only. This is not proven classification.
- Prior ambiguity: the bytes decode as JMP $5800 and fit exactly between NewGame and NameEntryInit. Code was judged more likely but unproven; no reader or caller is known. The accepted R1-L1 review stands.
- Verification: map.validate ok; rebuild byte-identical; maps/current.json, analysis/state.json and maps/pass-004.json have the same hash; unknown complement empty; input/game.nes and commentary/ unchanged.
- Structural diff (analysis/round-3/map_diff.py, output map-diff.txt): 1105 existing regions unchanged, one added; next_id goes from 1106 to 1107.

Completion, as two separate numbers:
- Evidence-backed: 131085 / 131088 bytes.
- User-authorized fallback: 3 bytes.

Total 131088 / 131088 classified, 0 unknown.

| Area | Code | Data | Text | Image | Padding | Unknown | Total |
|---|---|---|---|---|---|---|---|
| Header | 0 | 16 | 0 | 0 | 0 | 0 | 16 |
| Bank 0 | 0 | 0 | 16204 | 0 | 180 | 0 | 16384 |
| Bank 1 | 0 | 0 | 16081 | 0 | 303 | 0 | 16384 |
| Bank 2 | 0 | 0 | 16350 | 0 | 34 | 0 | 16384 |
| Bank 3 | 0 | 0 | 16287 | 0 | 97 | 0 | 16384 |
| Bank 4 | 0 | 0 | 15680 | 0 | 704 | 0 | 16384 |
| Bank 5 | 733 | 3938 | 0 | 11584 | 129 | 0 | 16384 |
| Bank 6 | 445 | 2441 | 0 | 13072 | 426 | 0 | 16384 |
| Bank 7 | 11743 | 1803 (3 fallback) | 1544 | 0 | 1294 | 0 | 16384 |

- Portable map: maps/pass-004-portable.json, sha256 7f56bd7cad6fdcde25c8aca1eda611e828baaa676979d70ff1f42e402a8e5929. The NES export uses the same JSON format as the internal map, and 488 region comments in the internal map quote ROM text (480 question openings, 8 prize texts). Those comments are cleared in the portable file; everything else is equal. It validates and rebuilds byte-identical. Do not share maps/current.json, maps/pass-*.json without the -portable suffix, or analysis/state.json: they carry the quotes.
- Gameplay and research: none. No new leads or toolkit findings.
- commentary/ still corresponds to pass-003 and needs a carry-over.

## Coordinator: round 3 disassembly accepted
- Independently rechecked: one region added, regions contiguous to 131088, hashes agree, maps validate, pass-004 byte-identical. Current phase: round 3 commentary and final audit, input checkpoint pass-004.

## Round 3, phase commentary: complete, final editorial audit done
- Input checkpoint: pass-004; map and state unchanged by this phase. The pass-003 commentary and its notes are preserved in analysis/round-2/ with checksums.
- Baseline: rebuilt with commentary.py prepare. 1106 / 1106 entries and 282 code units reviewed. 1105 entries carried over by id, offset, length and kind; region 1106 replaces the old gap entry.
- $C24C-$C24E: described as three bytes of unknown meaning, data only by the user-authorized fallback, with the JMP $5800 ambiguity. Not proven classification.
- Audit: source otherwise unchanged since round 2, confirmed by diff. Bank 5 driver, bank 6 screen builders and roughly half of the bank 7 code reread; no wrong comment found, ten short explanations added and three raw numbers replaced. The rest rests on rounds 1 and 2 (commentary/editorial-audit.md).
- Verification: commentary.py audit and verify are byte-identical; archive.py editorial_status returns complete with no reasons (read-only call).
- No new structural leads or toolkit findings.

ROM classification: 131085 / 131088 bytes backed by evidence, 3 by user-authorized fallback, 0 unknown.

## Coordinator terminal handoff, round 3
- Round 3 commentary accepted: commentary.py audit and verify rerun by the coordinator, both byte-identical; region 1106 wording checked in source and review.
- Fallback, reported separately from proven classification: [[115292,3]], authorized by the user, prior ambiguity "jmp $5800" versus data. Evidence-backed total: 131085 / 131088.
- No redirect: excluded by the user's request, and no new lead exists.
- Final handoff: analysis/handoffs/final.md (the pass-003 one is kept as round-2-final.md). archive-options.json updated. Nothing was archived, published or deleted. Open decision for the owner: ROM text quoted in map and state comments, see the final handoff.
