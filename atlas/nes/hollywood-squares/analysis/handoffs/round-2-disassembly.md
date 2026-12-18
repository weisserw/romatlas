# Handoff: round 2 disassembly (complete; ROM incomplete, 3 bytes unknown)

Input pass-002, output pass-003 (verified, byte-identical). Map sha256 f2cd7ac154d11c4afa1e2e2a323f5d031c0bb1aaf4e13d6c191748cdebea3e27.

ROM classification: 100.00% (131085 / 131088 bytes classified; 3 bytes unknown).

- R1-L2, verified: all 18 corrections applied; 17 labels and 4 evidence texts changed, nothing else (analysis/round-2/map-diff.txt). The Spr_Blank evidence differs from the proposal: $DBAB supplies its own OAM slot, so the $3F in the header is not used. Details: analysis/investigation.md.
- R1-L1, blocked: bank 7 $C24C-$C24E stays unknown under the accepted review. Do not retry without a new fact.
- No new leads and no gameplay run. Toolkit: no new findings; see analysis/toolkit-issues.md.

Next is commentary. commentary/ is untouched and still based on pass-002, so archive it under analysis/round-1/ before carrying it over to pass-003. While doing so, check that comments on the blank sprite do not claim slot $3F, and that $88 is described as a counter. The final editorial audit is still pending.

Disposable files from this pass are scratch/r2*, scratch/state-pass-002.json and scratch/map.json.
