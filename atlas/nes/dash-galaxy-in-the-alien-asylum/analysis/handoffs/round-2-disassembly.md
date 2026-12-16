# Round 2 disassembly handoff (pass-002)

ROM classification: 99.99% (65548 / 65552 bytes classified; 4 bytes unknown).

- Checkpoint: **pass-002** - maps/pass-002.json (sha256 c591e015...4030), generated/pass-002,
  analysis/pass-002-verification.json (ok, byte_identical). Internal store analysis/state.json;
  export maps/current.json (566 regions). map.validate ok.
- Per-bank counts: analysis/progress.md (Round 2 pass-002); ledger analysis/investigation.md.
- Work script + re-checks: analysis/pass-002/ (apply_pass002.py, anim_verify.py, rle_verify.py, l003_verify.py).

## Applied (all leads verified)
- L-002: DemoInputScript now physical 5034..5096 (62 bytes, $939a-$93d7), Data/Static, labelled.
- L-003: new Code/Static regions phys 13141+3 ($b345) and 13477+3 ($b495), `jmp $b0c6`; reachability unresolved.
- L-010/L-011/L-012/L-013: pass-001 generic Data blocks replaced by labelled sub-regions exactly as in
  analysis/redirect/r1-a1/split_proposal.json (AnimScriptPtrLo..AnimScripts; SpawnTemplates..ElevatorHighNametableRle
  + unlabelled generic tail $ffb5-$fff9; BgPalettePtrLo..RoomMetatilePtrHi; FloorMetatiles..FloorMetatilePtrHi;
  MetatileTypeIndex, TileTypeTable).

## Commentary re-key notes
- Removed map region IDs 42, 338, 345, 384, 466, 520; new regions have new IDs (annotations are keyed by CPU
  address, so only boundaries matter). Regenerate commentary/before from pass-002.
- New region boundaries (CPU, bank = fixed 32K CNROM): $939a-$93d7 (DemoInputScript grows by 1; drop the
  "unclassified $93d7" note in 02_core.txt); code at $b345 and $b495 (drop unknown notes there);
  data starts at $baed,$baf2,$baf7,$bb47,$bb4c,$bb51,$bba1,$bbe1,$be84,$bf0b; $c5ac,$c6c9,$c702; $cec4,$cf93;
  $df9f,$dfe3,$e027; $ed18,$ed88,$eda6,$edc4,$ee00,$ef32,$ef55,$ef78,$ef9b,$efbe,$efe1,$f004,$f04c,$f15f,$f193,
  $f249,$f263,$f27d,$f27f,$f286,$f28e,$f2aa,$f969,$fbee,$fe01,$ffb5.
- Map labels now exist at those starts using split_proposal names; some differ from commentary names
  (e.g. map Set3FrameWidths at $ef32 vs commentary FrameWidths; FloorScripts at $f2aa; FloorMetatiles replaces
  MetatileData_C5AC). Commentary L directives at the same addresses should rename consistently (avoid duplicate names).
- Pending commentary fix from L-011: EnemyAI_20 ($c94c) `#<(ElevatorHighNametableRle+263)`/`#>` is not a pointer
  (ObjectTileProbe offsets X=$08, Y=$ff).

## Unresolved / for redirect
- 4 unknown bytes $964f, $9bf3-$9bf4, $e7c0 (no new evidence; round-1 redirect rejection review stands).
- L-014 sound layout (0 classification bytes), L-006/L-007/L-009 semantic only.
- Evidence hygiene: r1-a1 anim_extent.py (+5 terminators) does not reproduce anim_extent.txt; pass-002/anim_verify.py is the reproducible check.
- Gameplay: all scenario milestones already visited (incl. ending); no new play this pass (no structural gain available).

## Toolkit
analysis/toolkit-issues.md: TI-001, TI-002 unchanged; no new toolkit issues found.

Status: incomplete (4 unknown bytes); pass completed normally.
