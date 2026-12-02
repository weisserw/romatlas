# Disassembly fallback — explicit batch exception

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).
This is classification including the explicit user-directed Manual exception: 65,551 structurally evidence-backed bytes plus 1 Manual generic Data byte of unknown meaning. It does not prove the final byte is data or every byte structurally proven. Code=22,278; Data=43,274 (43,273 evidence-backed +1 fallback).

Before any edit, independently computed the unique physical complement from analysis/state.json: exactly offset 32188 length 1, physical [$7DBC,$7DBD), CPU [$FDAC,$FDAD), fixed PRG banks [0,1,2,3], byte $60. Retained analysis/disassembly-fallback-complement-before.json. The <=10-byte user exception applied; no larger range was annotated. Supported map.annotate assigned region317 Data, provenance Manual, unknown meaning, with explicit user-directed fallback evidence/comment. Confidence describes the requested assignment, not structural proof. Prior sound rejection review remains unchanged: preceding pulse setup ends FDAB with RTS, FDAC is isolated RTS, UpdatePickup begins FDAD; intentional empty routine versus padding remains unresolved. See analysis/terminal-handoff.md and analysis/redirect/r002-a/rejection-review.md. No redirect research or gameplay replay.

All prior 316 regions retained byte-for-byte as records. map.validate, map.save analysis/state.json and map.export maps/current.json succeeded. New maps/pass-003-manual-fallback.json / generated/pass-003-manual-fallback rebuilt byte-identically; analysis/pass-003-manual-fallback-verification.json confirms. Full validation/identity summary: analysis/disassembly-fallback-verification.json; accepted RPC: analysis/disassembly-fallback-rpc-accepted.json. Initial request lacked required id and was rejected transactionally; retained analysis/disassembly-fallback-rpc.json, then corrected id=0 using supported schema. No toolkit issue added for caller omission.

| Physical bank | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| header | 0 | 16 | 16 | 0 |
| PRG 0 | 6090 | 2102 | 8192 | 0 |
| PRG 1 | 3141 | 5051 | 8192 | 0 |
| PRG 2 | 7010 | 1182 | 8192 | 0 |
| PRG 3 | 6037 | 2155 | 8192 | 0 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |

PRG3 includes the single Manual fallback. No execution coverage added. All previous evidence/gameplay/scenarios/history preserved. Toolkit findings NES-001 and NES-002 remain documented in analysis/toolkit-issues.md, with no new issue or toolkit edit. Original ROM hash unchanged: 4728808a5afc3bff8b4bbef8db946e04e95cdf89b225a2fe1e2a9006a9152f10.

Disassembly pass complete under batch exception; final completion pending separate full current-source commentary/rebase and editorial checks. Commentary source and frozen baselines were left unchanged for the next worker. Do not treat the prior terminal incomplete handoff as current counts; retain it as historical structural reasoning. No archive, cleanup, deletion or publication. Disk inspected before batch (869MiB free; scratch84KiB); handoff storage check recorded separately.

Handoff disk check: 866MiB free; analysis/scratch84KiB. No deletion.
