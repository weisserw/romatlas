# Round 4 disassembly handoff

Input: checkpoint pass-003 (analysis/state.json restored via map.load). Output: **pass-004**
(maps/pass-004.json, generated/pass-004, analysis/pass-004-verification.json). input/game.nes sha256 unchanged
(20bf7c5f...f71b). Toolkit binary unchanged (configured /root/romatlas/target/release/romatlas).

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Status: pass complete, ROM incomplete (1 B unknown: bank 2 $8E6E, physical 20094; accepted residual L-R2-001).

## Per-bank counts (classified / unknown)
- iNES header: 16 / 0
- PRG banks 0, 1, 3-15: 8192 / 0 each
- PRG bank 2: 8191 / 1 ($8E6E, physical 20094)
- CHR ROM: 131072 / 0
- Kinds: Code 43991, Data 87096, Image 131072 (unchanged). Region count 1348 (unchanged). No boundary or kind change
  (set of (offset, length, kind) identical to pass-003).

## Provenance changes (L-RD3-001, verified)
- Script: analysis/tools/r4_promote_observed.py (copy of r3 script; evidence prefix "Round 4 (L-RD3-001)";
  artificial note cites S14-S28 incl. boss B/C/D lethal-hit emulation).
- Dry run (analysis/round-4/promote-dry.txt) reproduced the 38 NEWFULL (id, offset, length) entries of
  analysis/redirect/r3-a/promote-dry.txt exactly: 38 regions, 2325 B, 0 ctx mismatches. Applied
  (analysis/round-4/promote-apply.txt); a second dry run promotes 0.
- Banks 0, 1, 6, 10, 11, 14, 15 (boss B/C/D defeat/end/part code, round 1/2 clear paths).
- All 38 fetched only in artificial-state scenarios; their evidence says so. Natural reachability NOT established.
- Observed Code regions: 686 / 27095 B -> 724 / 29420 B. 60 partially fetched Static regions stay Static, unsplit.

## Verification
- map.validate OK (after apply and before save).
- maps/current.json exported; identical to maps/pass-004.json.
- `python3 run.py checkpoint pass-004`: byte_identical=true, map sha256 5a370167afac5766c7530f4d66f7ce9c8d46a78bde978b36904a794bbc0d63b9.

## Leads
- L-RD3-001: verified/applied (complete; do not retry).
- L-RD3-002: still ready, for commentary (boss C/D/B exit-flag results, round 1/2 map-end columns 240/272).
- L-R2-001 ($8E6E): unchanged; no new evidence class this pass (no new traces). Keep unknown.
- L-R2-002 (natural round-4 train gaps / natural round-3 end), L-C2-001, L-R1-008: deferred as in round-3 redirect.

## Gameplay / static
No new gameplay run: all six round clears and the ending are visited (S01-S28); remaining items are natural-play
reachability only and give no concrete gain. No static discovery work: no unknown bytes besides the accepted residual.

## Next
Commentary round 4 (map changed vs the round-3 baseline by provenance only; apply L-RD3-002). Expected terminal
outcome: incomplete with the accepted 1-byte $8E6E residual.

## Toolkit
No new toolkit issues; TK-001..TK-004 unchanged (analysis/toolkit-issues.md).
