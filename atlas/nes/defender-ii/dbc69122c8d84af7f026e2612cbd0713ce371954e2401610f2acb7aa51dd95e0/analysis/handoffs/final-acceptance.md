# Final acceptance handoff (pass-003)

Status: COMPLETE. All completion criteria in goal.md are met (see below).
Input checkpoint pass-003: maps/current.json == analysis/state.json ==
maps/pass-003.json, sha256 66faeca33959fae69b289e496054fbe9c7a6beafcd174f063bc3817d18a9ab82.
ROM input/game.nes sha256 dbc69122c8d84af7f026e2612cbd0713ce371954e2401610f2acb7aa51dd95e0
(unchanged). No map change, no new checkpoint; configured binary
/root/romatlas/target/release/romatlas used; toolkit not modified.

## Commentary audit
`python3 /root/romatlas/scripts/commentary.py audit <workspace>` PASSED
(commentary/audit.json): ok true, byte_identical true, reviewed_regions 259,
reviewed_units 526, editorial_audit true; source game.asm sha256
2b308716dd83e13b3c22bb81310334254d8847313b8f93189cadfa4138ff3b89. Reading copy
commentary/reading-after.asm refreshed by the audit.
Editorial audit record: commentary/review.json editorial_audit (status reviewed,
6 findings) and commentary/editorial-audit.md. Lead L10 applied and marked verified
in analysis/leads.json (MoveFiringEnemies rule corrected; mutant OBJ_TARGET_X has no
reader; MutantHoldFlag dead path annotated; uncertainties.md items moved to resolved).

## Verification
- Commented source: fresh rebuild byte-identical (audit above).
- Phase-1 generated source: `romatlas verify input/game.nes --generated generated/pass-003`
  -> {"byte_identical":true,"ok":true} (re-run at final acceptance).
- Map: `romatlas map validate --rom input/game.nes maps/current.json` -> {"ok":true}.

## Classification (recomputed from maps/current.json)
ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).
259 regions, no gaps or overlaps.

Per bank (classified / unknown):
- iNES header (0-15): 16 / 0 (Data 16).
- PRG bank 0, CPU $C000-$DFFF: 8192 / 0 (Code 7326, Data 796, Text 70).
- PRG bank 1, CPU $E000-$FFFF: 8192 / 0 (Code 3985, Data 1951, Padding 2256).
- CHR ROM: 8192 / 0 (Image 8192).

## Execution provenance (code only)
- Observed: 10811 bytes (PRG0 6990, PRG1 3821), from natural input-only traced play.
- Static: 500 bytes (PRG0 336, PRG1 164); reachability/provenance only (no static
  route, invariant guards, or rare states; analysis/redirect/r2-a/static-island-review.md).
Non-code regions (Data, Text, Padding, Image) carry Static provenance.

## Residual uncertainties (accepted; commentary/uncertainties.md)
- Enemy group identities beyond Defender-style mechanics (Obj0540 tentatively a baiter).
- Sound-effect identities inferred from requesters only.
- Var_BC / $0100: written, no reader found.
- Scanner scaling constants and some timer periods read, not tested.
- 500 B Static code reachability (does not affect classification).

## Toolkit issues
analysis/toolkit-issues.md (TI-1..TI-4; no new issues at final acceptance).

## Completion criteria (goal.md)
"Declare complete only when every byte has evidence-backed classification, required
annotations, valid maps, final commentary audit and byte-identical verification."
- Every byte has evidence-backed classification: yes (24592/24592, 0 unknown).
- Required annotations: yes (259 entries / 526 units reviewed; editorial audit recorded).
- Valid maps: yes (map validate ok).
- Final commentary audit: yes (passed).
- Byte-identical verification: yes (commented source and generated pass-003).
All criteria are met. Workspace not archived, published or cleaned up.
