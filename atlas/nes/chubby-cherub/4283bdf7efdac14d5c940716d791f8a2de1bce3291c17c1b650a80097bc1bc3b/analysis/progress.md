# Disassembly progress

Coordinator: goal.md (sequential phase workers via Agent tool).
ROM: NROM (mapper 0), 32 KiB PRG + 8 KiB CHR, sha256 4283bdf7…bc3b.

## Coordinator log

| Round | Phase | Status | Input checkpoint | Output checkpoint | Verification | Leads consumed/produced | Handoff |
|---|---|---|---|---|---|---|---|
| 1 | disassembly | complete (pass ended 2026-11-29) | baseline | pass-001 (map sha256 cb1f7eef…3dc) | byte_identical true | produced L-001..L-006 | analysis/handoffs/round-001-disassembly.md |
| 1 | commentary | complete 2026-11-29 (audit deferred to final acceptance) | pass-001 | commentary/source/game.asm (sha256 78ca85b4…ad70), reading copy commentary/reading-after.asm | commentary verify byte-identical | consumed none; questions for redirect: L-001/L-006 $AFE3, PlayerFall bonus B, boss, L-005, $06FF | analysis/handoffs/round-001-commentary.md |
| 1 | redirect | complete 2026-11-29 (attempt r1-a1) | pass-001 + commentary | — (no map change) | n/a | updated L-001..L-006; produced ready L-007, L-008 | analysis/handoffs/round-001-redirect.md |
| 2 | disassembly | complete 2026-11-29 | pass-001 | pass-002 (map sha256 93eae6b1…34c3) | byte_identical true | consumed L-007; updated L-002; produced L-009 | analysis/handoffs/round-002-disassembly.md |
| 2 | commentary | complete 2026-11-29 (audit deferred to final acceptance) | pass-002; round-1 commentary preserved at analysis/round-1/commentary/ | commentary/source/game.asm sha256 0d9e3931…98ec; reading copy commentary/reading-after.asm | commentary verify byte-identical | consumed L-008, L-009 (applied) | analysis/handoffs/round-002-commentary.md |
| 2 | redirect | complete 2026-11-29 (attempt analysis/redirect/r2-a1/) | pass-002 + round-2 commentary | no map change | n/a | resolved L-003, L-004; produced ready L-010 (Static->Observed 1300 B), L-011 (commentary); rejection review for residual 960 Static B in handoff | analysis/handoffs/round-002-redirect.md |
| 3 | disassembly | complete 2026-11-29 | pass-002 | pass-003 (map sha256 7e3ef8bf…8c0b) | byte_identical true | consumed L-010; L-011 still ready (commentary) | analysis/handoffs/round-003-disassembly.md |
| 3 | commentary | complete 2026-11-29 (audit deferred to final acceptance) | pass-003; round-2 commentary preserved at analysis/round-2/commentary/ | commentary/source/game.asm sha256 f2b5ba42…9a7b; reading copy commentary/reading-after.asm | commentary verify byte-identical | consumed L-011 (applied) | analysis/handoffs/round-003-commentary.md |
| 3 | redirect | complete 2026-11-29 (attempt analysis/redirect/r3-a1/) | pass-003 + round-3 commentary | no map change | n/a | produced L-012 (commentary-only); rejection review => terminal after L-012 | analysis/handoffs/round-003-redirect.md |
| 4 | disassembly | skipped (no map-changing lead; L-012 is commentary-only; map stays pass-003) | pass-003 | pass-003 | pass-003 verification reused | — | — |
| 4 | final acceptance commentary | complete 2026-11-29 (commentary.py audit ok, editorial_audit reviewed) | pass-003 + round-3 commentary | commentary/source/game.asm sha256 62cc7191…8059; reading copy commentary/reading-after.asm; commentary/audit.json | audit + fresh verify byte_identical true; map validate ok | consumed L-012 (applied) | analysis/handoffs/round-004-final-commentary.md |

Notes: disk free ~2.2 GB at start (92% used) — keep scratch small.

### 2026-11-29 coordinator resume
Round 1 disassembly was interrupted without a handoff. state.json (06:56 Nov 26) already
holds 352 regions covering all 40976 file bytes (Code 15637, Data 16364, Image 8192,
Padding 783); no unknown kind present. Scratch artifacts from campaigns 1-3 are in scratch/.
Relaunching the round-1 disassembly worker to resume: verify, finalize evidence, scenarios,
and write analysis/handoffs/round-001-disassembly.md.

### 2026-11-29 round-1 disassembly pass result
ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

| Segment | Code Observed | Code Static | Data | Padding | Image | Unknown |
|---|---|---|---|---|---|---|
| iNES header (16) | 0 | 0 | 16 | 0 | 0 | 0 |
| PRG $8000-$9FFF (8192) | 5767 | 1812 | 613 | 0 | 0 | 0 |
| PRG $A000-$BFFF (8192) | 2850 | 1722 | 3620 | 0 | 0 | 0 |
| PRG $C000-$DFFF (8192) | 1070 | 2616 | 4506 | 0 | 0 | 0 |
| PRG $E000-$FFFF (8192) | 0 | 0 | 7409 | 783 | 0 | 0 |
| CHR (8192) | 0 | 0 | 0 | 0 | 8192 | 0 |

- Checkpoint pass-001: maps/pass-001.json (sha256 cb1f7eef73c98449e2a5b0851115d9ca6bac8cd537e3241aa6806bc43c3e53dc),
  generated/pass-001, analysis/pass-001-verification.json (ok, byte_identical true). map.validate ok.
- Execution coverage (separate metric): 9687 code bytes observed; trace 7974 unique instructions, 0 dropped.
- Scenarios: analysis/scenarios.json (SC-01..SC-10). Leads: analysis/leads.json (L-001..L-006).
- Toolkit: 1 confirmed bug (TK-001, non-blocking) in analysis/toolkit-issues.md; no new findings.
- Status: classification complete by byte count, ROM NOT declared complete (commentary/editorial
  gates pending; open leads L-001..L-006).

### 2026-11-29 round-1 redirect, attempt r1-a1 (analysis/redirect/r1-a1/)
Input checkpoint pass-001 (map sha256 cb1f7eef…3dc) + commentary source 78ca85b4…ad70. No map,
ROM, source or binary changes (research/lead records only).
- Static: L-005 audit (one constant-branch/data join, confirmed), $06FF writers (only TitleLoop $8053),
  $AFE3 reference search (none; L-001 unreachable), ending audit (none; L-006).
- Runtime (bounded, mostly artificial-state; scripts e1..e6c + logs in the attempt dir): stage-clear
  tally (4 stage groups), boss fight stage index 2 through stun/clear, pit fall -> bonus B,
  bonus B clear, bonus A time-out death, attract demo + Start abort, shooting. 1781 new
  instruction starts, all inside Static Code on existing boundaries -> 3658 static bytes observed.
- Trace aggregates in the live serve session were cleared once (trace.clear) for speed; the
  pre-redirect coverage set is preserved in cov_before_pass001_starts.json.
- Leads: L-007 (provenance upgrade, ready), L-008 (commentary corrections, ready); L-001/L-006
  resolved-negative, L-002 resolved (scope corrected), L-005 verified, L-003/L-004 deferred.
- Handoff: analysis/handoffs/round-001-redirect.md. Toolkit: TK-003 (trace overhead).

### 2026-11-29 round-2 disassembly pass result
ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

| Segment | Code Observed | Code Static | Data | Padding | Image | Unknown |
|---|---|---|---|---|---|---|
| iNES header (16) | 0 | 0 | 16 | 0 | 0 | 0 |
| PRG $8000-$9FFF (8192) | 6537 | 1042 | 613 | 0 | 0 | 0 |
| PRG $A000-$BFFF (8192) | 3791 | 781 | 3620 | 0 | 0 | 0 |
| PRG $C000-$DFFF (8192) | 3249 | 437 | 4506 | 0 | 0 | 0 |
| PRG $E000-$FFFF (8192) | 0 | 0 | 7409 | 783 | 0 | 0 |
| CHR (8192) | 0 | 0 | 0 | 0 | 8192 | 0 |
| Total (40976) | 13577 | 2260 | 16164 | 783 | 8192 | 0 |

- Checkpoint pass-002: maps/pass-002.json (sha256 93eae6b1cd6e9daaab39b7aba730b8c764fd66c163b4a36861595976a4b234c3),
  generated/pass-002, analysis/pass-002-verification.json (ok, byte_identical true); map.validate ok; 433 regions.
- Changes are provenance-only (Static -> Observed 3890 bytes: L-007 3658 + R2-E7 232); byte-kind map identical to pass-001.
- L-007 applied (artificial vs natural wording per piece); L-002 scope correction recorded in evidence; new run
  SC-17 (last-page goal boxes, artificial) -> L-009 for commentary. Details: analysis/investigation.md round 2.
- Toolkit: TK-004 (no representation for skip-byte overlapping instructions) added to analysis/toolkit-issues.md.
- Status: classification complete by byte count; ROM NOT declared complete (commentary must be refreshed against
  pass-002: L-008, L-009; editorial gates pending).

## Round 2 commentary (2026-11-29)
Commentary rebased on pass-002 (round-1 commentary preserved at analysis/round-1/commentary/); L-008/L-009 applied; verify byte_identical; handoff analysis/handoffs/round-002-commentary.md.

## Round 2 redirect (2026-11-29, attempt r2-a1)
- Input: pass-002 (map 93eae6b1...34c3) + commentary game.asm 0d9e3931...98ec. No map/ROM/source/binary change.
- Ready leads: L-010 (provenance Static -> Observed, 1300 bytes, artificial scenarios; Static would fall
  2260 -> 960), L-011 (commentary: SkyPaletteAux vestigial, bosses 1-3 confirmed, data-table extents tiled,
  bonus-B ItemPageLists overflow, part-10/mid-gate confirmations). L-003/L-004 resolved.
- Scenarios SC-18..SC-22 added (bosses 1-3, bonus-B item load, later-stage sweep, part 10, mid gate).
- Toolkit: TK-005 (trace.configure kinds:null). Live session trace aggregates cleared at r2-a1 start.
- Handoff: analysis/handoffs/round-002-redirect.md (includes residual ledger + rejection review).

### 2026-11-29 round-3 disassembly pass result
ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

| Segment | Code Observed | Code Static | Data | Padding | Image | Unknown |
|---|---|---|---|---|---|---|
| iNES header (16) | 0 | 0 | 16 | 0 | 0 | 0 |
| PRG $8000-$9FFF (8192) | 7204 | 375 | 613 | 0 | 0 | 0 |
| PRG $A000-$BFFF (8192) | 4216 | 356 | 3620 | 0 | 0 | 0 |
| PRG $C000-$DFFF (8192) | 3457 | 229 | 4506 | 0 | 0 | 0 |
| PRG $E000-$FFFF (8192) | 0 | 0 | 7409 | 783 | 0 | 0 |
| CHR (8192) | 0 | 0 | 0 | 0 | 8192 | 0 |
| Total (40976) | 14877 | 960 | 16164 | 783 | 8192 | 0 |

- Checkpoint pass-003: maps/pass-003.json (sha256 7e3ef8bf86743bd17427b6d6388e2f30262f48e663b0952f2fcb91c7a3868c0b),
  generated/pass-003, analysis/pass-003-verification.json (ok, byte_identical true); map.validate ok; 456 regions.
- L-010 applied: 1300 bytes Static -> Observed ("observed in artificial/patched scenario", r2-a1 E1/E2/E4/E5/E6;
  natural reachability not claimed); 23 new regions from splits at instruction boundaries. Byte-kind map identical
  to pass-002; all pass-002 region starts and the 14 labels preserved.
- Toolkit: no new issues (TK-001/TK-003/TK-004/TK-005 unchanged, analysis/toolkit-issues.md).
- Status: classification complete by byte count; ROM NOT declared complete (commentary must be rebased on pass-003
  and L-011 applied; editorial gates pending).

## Round 3 commentary (2026-11-29)
Commentary rebased on pass-003 (round-2 commentary preserved at analysis/round-2/commentary/); L-011 applied; 456/456 reviewed, 643 units; verify byte_identical; handoff analysis/handoffs/round-003-commentary.md.

## Round 3 redirect (2026-11-29, attempt r3-a1)
Input pass-003 + round-3 commentary. Ready: L-012 (commentary only: bonus-B overflow items are inert -
@bonus_b_frame never calls UpdateItems/CollectItem, item OAM stays hidden; life icons = Lives,
runtime-confirmed). Scenarios SC-23/SC-24 added. No classification lead (0 unknown; 960 Static reviewed).
Rejection review in analysis/handoffs/round-003-redirect.md: terminal recommended after L-012 is applied.


### 2026-11-29 coordinator: rejection review accepted
Inspected analysis/handoffs/round-003-redirect.md "Rejection review" against commentary source
(LivesEnabled sole writer at TitleLoop; SceneScriptFrame jump-table structure). Residuals are
provenance-only (960 Static code bytes) and designer-intent semantics; no corrected inference or
discriminating test remains. Every byte is classified, so the remaining gate is final acceptance:
apply L-012, full editorial audit (commentary.py audit), fresh byte-identical verification.

### 2026-11-29 coordinator: terminal handoff
Workflow reached its documented terminal handoff: every byte classified (100.00%, 40976/40976),
final editorial audit passed, fresh byte-identical verification, map valid. Final checkpoint pass-003.
Summary: analysis/handoffs/final-handoff.md. archive-options.json written (documents/omitted_documents);
archive not executed. Orchestration complete; ROM status remains whatever the archive/acceptance
step records — residual 960 Static (unobserved) code bytes and designer-intent uncertainties documented.
