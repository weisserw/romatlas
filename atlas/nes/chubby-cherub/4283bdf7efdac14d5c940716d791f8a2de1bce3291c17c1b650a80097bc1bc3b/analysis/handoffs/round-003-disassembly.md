# Round 3 - disassembly handoff

Status: phase COMPLETE (single pass). Not terminal: commentary must be rebased on pass-003 and L-011 applied.

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

## Checkpoint
- Input pass-002 (map sha256 93eae6b1…34c3). Output **pass-003**: maps/pass-003.json
  (sha256 7e3ef8bf86743bd17427b6d6388e2f30262f48e663b0952f2fcb91c7a3868c0b), generated/pass-003,
  analysis/pass-003-verification.json: ok, byte_identical true. map.validate ok. state.json saved,
  maps/current.json == pass-003.
- Counts: Code 15837 = Observed 14877 + Static 960; Data 16164; Padding 783; Image (CHR) 8192; 456 regions.
- Byte-kind map identical to pass-002; only provenance of the 1300 L-010 bytes changed; 23 new region
  starts (splits at instruction boundaries); all pass-002 starts and 14 labels preserved.

## Work done
- L-010 (verified/consumed): 58 runs / 619 starts from analysis/redirect/r2-a1/static_observed_r2.json
  re-confirmed in live coverage and on decode boundaries, applied as Observed with "artificial/patched
  scenario, natural reachability not claimed" evidence. Script analysis/disasm-r3/apply_l010.py,
  pieces analysis/disasm-r3/l010_pieces.json.

## For commentary (next phase)
- Rebase on pass-003: new region boundaries inside former Static regions (list in l010_pieces.json),
  regions formerly "Code; Static" in L-010's source list are now Observed (artificial). No kind/label change.
- L-011 still ready (SkyPaletteAux vestigial, bosses 1-3, table extents, bonus-B ItemPageLists overflow,
  part-10/mid-gate confirmations).

## Remaining / deferred
- 960 Static code bytes per the residual ledger in analysis/handoffs/round-002-redirect.md
  (orphans; LivesEnabled=0 gate; rare ordinary branches). Provenance polishing only; no classification
  question depends on them. Gameplay not rerun (SC-01..SC-22 cover all milestones; no ending exists).

## Toolkit
No new toolkit issues; TK-001/TK-003/TK-004/TK-005 unchanged in analysis/toolkit-issues.md. Toolkit not modified.
Live daemon scratch/rpcd.py (/tmp/ra4283.sock) still running with the pass-003 map loaded.
