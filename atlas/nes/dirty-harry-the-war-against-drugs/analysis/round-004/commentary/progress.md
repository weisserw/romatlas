# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 002 complete current-source readability

Input: maps/pass-002.json / analysis/state.json, SHA256 `4a8b85574fd5235ad0916511b79baf5588297f88f710147202a293da9dfd84bd`. The ENTIRE prior commentary is preserved at analysis/round-002/commentary-pass-001 before fresh preparation; prior source SHA256 `79172499526ccb2a4a350a1c0b617b7b09a8fe0a74ccabf4430d42e3e4188472`. Fresh frozen before/baseline/phase1-state match pass 002.

Physical instruction-level carry preserved 7,146 prior instruction edits (the former Static BRK is now data). Added readability for all 25,955 newly classified code bytes. All 18,443 instruction starts / 41,966 code bytes now have unit coverage across banks 6/7/8/9/12/13/15/29/30/31. Reviewed all 3,411 scaffold regions covering physical 0..393232; 448 code units plus 92 data/text/image units, including all 20 valid prior named data reviews. New table records are explicitly consumer anchors, without invented full-table extents. Local notes cover generic data and all 111 emitted unknown ranges / 2,293 bytes (112 bank-split ranges). Coverage: analysis/commentary-round-002/coverage.json. No remaining current-source readability ranges.

Descriptions explain completed spawn scanners, actor/encounter task state machines, packed resource/phase fields, contacts, world/room transitions, inventory digits/cursor, terminal tasks and data consumers. Existing useful names and prose were carried by physical identity; affected summaries and boundaries were revised. Added RAM/table aliases and canonical service-forwarding names, with button constants restricted to input predicates. Corrected the four-byte sprite record contract and exact $ff sentinel, sound wrapper's temporary service bank 29 and sound-pair restoration, world-event $d022 Data boundary, and scenario/ending provenance. Unknown enemy/tile/music/sample identities remain ordinary local uncertainty.

A specific Static code/data conflict at PRG31 $e198..$e1ad is explained in source and published for redirect in analysis/commentary-round-002/redirect-questions.md. Source preserves the checkpoint's exact decoder output, including unofficial NOPs; commentary made no structural edits. Ending remains unvisited. Static terminal task mechanics do not imply runtime/natural reachability.

Final fresh verify: byte_identical=true, ok=true. Source game.asm SHA256 `83406a1b7a53bc95bf3f5b9f6017fdef71ec0f8fe627ea598b84d888cd57c846`; reading-after refreshed, SHA256 `5ddcd42ebe2c5268a5bab826a2028430fc7bc5a8ccd31b6d26538a85c2c889a5`. ROM unchanged. Final editorial_audit intentionally pending; no final audit run. Classification remains 99.42%, independent of completed current-source readability.

Toolkit: no new toolkit issues found; existing NES-001 remains a documentation/input-validation issue, no blocker (analysis/toolkit-issues.md). No toolkit edits, disassembly/redirect execution, cleanup, publication or final archive. All evidence/source/assets local. Disk 28 GiB free. Handoff: analysis/handoff-commentary-round-002.md.

## Round003 complete current-source readability

Preserved entire prior commentary at analysis/round-003/commentary before fresh preparation against pass003. Reused18432 exact physical instruction edits and539 valid prior units; added100 changed-code units for1517new instruction bytes (1515newCode +2boundaryCode). Reviewed all761newData and21correctedData bytes; all3453scaffold records/639semantic units reviewed, remaining readability0. Compound old routines retain review across their inline Data words. Finite world-action extent, normal RemoveObject return, mapper context invalidation, text/rectangle/selector contracts and PPU loop boundary are corrected/explained locally.17unknown bytes retain honest local notes and current uncertainties.

Fresh verify byte_identical=true/ok=true; reading copy refreshed. SourceSHA25631c4d9ef3324f04dbac2fe789e12448a6bacad571f1a18fab4c5a137527deabf. ROM unchanged; map/state0f20e46fcfab8fae9797b3302c47533e7162f9244049b765fa1a9067552fe424. Final editorial audit pending; classification INCOMPLETE despite rounded100.00%. No new toolkit issues found; existingNES-001 nonblocking. All writes done; see analysis/handoff-commentary-round-003.md and analysis/commentary-round-003/coverage.json.
