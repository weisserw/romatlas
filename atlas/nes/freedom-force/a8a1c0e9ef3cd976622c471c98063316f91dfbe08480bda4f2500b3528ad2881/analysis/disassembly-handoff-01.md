# Round 1 disassembly handoff — incomplete, ready for commentary

Configured release binary unchanged; input ROM unchanged. Freedom Force (Sunsoft NES), exact revision unverified. MMC1;128KiB PRG+128KiB CHR. Baseline established once and verified. Final internal state and portable map validated; **pass-001 byte-identical**: [verification](pass-001-verification.json), [frozen map](../maps/pass-001.json), [source](../generated/pass-001/game.asm). Map SHA256 `0e0eceaf8035fe3ec2191c22bc2daa8988e0edd0bda695e310bb12113caa21d5`.

ROM classification: 54.85% (143797 / 262160 bytes classified; 118363 bytes unknown).

| PRG 8KiB bank | Code | Data | Unknown |
|---|---:|---:|---:|
| 0 | 557 | 611 | 7024 |
| 1 | 0 | 2000 | 6192 |
| 2 | 0 | 0 | 8192 |
| 3 | 1537 | 0 | 6655 |
| 4 | 0 | 144 | 8048 |
| 5 | 0 | 0 | 8192 |
| 6 | 0 | 144 | 8048 |
| 7 | 1411 | 0 | 6781 |
| 8 | 0 | 503 | 7689 |
| 9 | 0 | 0 | 8192 |
| 10 | 755 | 0 | 7437 |
| 11 | 0 | 0 | 8192 |
| 12 | 1351 | 0 | 6841 |
| 13 | 627 | 0 | 7565 |
| 14 | 1540 | 204 | 6448 |
| 15 | 1255 | 70 | 6867 |

Header:16 data. CHR banks0–15: each8192 image bytes,0 unknown.

370 regions;9033 code bytes (7155 Observed,1878 Static),134764 non-code bytes. All143797 classified bytes have evidence and structural comments. Execution and commentary are separate: source readability has not been reviewed; no whole-ROM completion claim. Exact residual complement: [unknown-final.json](evidence/unknown-final.json); [counts](evidence/classification-final-summary.json).

Scope/evidence: accepted fetch contexts from startup/menu and artificial stages, plus conservative contextual static successors. No overlaps or guessed indirect targets. Header16 bytes, vectors6 bytes, CHR131072 bytes classified by hardware allocation/tile representation. Generic PRG data is only29 uniform runs>=64 bytes (3670 bytes), split at changes/banks and checked against instruction evidence; no padding/fill meaning asserted. These runs are independently supported despite ambiguous adjacent material. No blanket patterned-bank classification: coherent cloned code at physical0x4360 and analogous blocks is a concrete competing interpretation.

Scenarios ([recipes](scenarios.json), [research](gameplay.md)): startup/menu naturally reached; Zapper required for selection and firing. Verified artificial menu acceptance: clean snapshot, finish operation, RAM DE=$64, PC=$E613, slots[6,7,14,15]. Verified post-briefing stage load: initialized snapshot, stage fields$0510/$0520=1or5, PC=$E664. Stage1 airplane and stage5 hideout/actors confirmed on screen and by fetches ([stage1](evidence/stage1-settled.png), [stage5](evidence/stage5-advance.png)); standard buttons cannot exercise shooting. Stage2 run exhausted operation budget before capture, no visit claim. C2=$3C became$80 over90frames without immediate stage advancement; that shortcut is not verified. Stage5 clear-branch entry PC$E7E9+90frames remained in wait/hideout; ending not reached. Bonus/codebreaker deferred because its transition contract is unresolved; manual says after scenes2/4, Select exits.

Corrections: long-lived server exited143 before600-frame wait began; wait is not evidence. Initial overlapping file-client experiments superseded by isolated standalone batches and confirmed snapshots. Early fixed-bank decodes supplied CPU address16too high; physical bytes/absolute references remain valid; corrected helper/setup decodes saved. No classification uses these incorrect execution views. run.py serve restores state automatically; final batch preserved earlier region IDs/classifications and added18 regions/384 bytes. No operation currently required for this phase.

Lead outcomes and redirect frontier ([ledger](leads.json), [investigation](investigation.md)):
- L01/L02 verified menu bypass and stage-loader routes; reuse snapshots.
- L03: physical0x1C068–0x1C07D inline dispatcher pops return address and jumps through selected inline word. Recover supported selector domains/callsite table boundaries; helper body and observed paths accepted, unknown handler/table bytes preserved.
- L04: inspect coherent legacy-code copies among patterned PRG banks, exact boundaries and effective CPU contracts. Generic data is still valid on independently clear slices; missing natural caller alone is not rejection.
- L05 immediate C2 stage-finish recipe rejected in tested state only; consumer/phase prerequisites unresolved. L06 inspect EEB0/C000 wait and stage5-clear caller contracts from ending-followthrough snapshot; bonus and ending remain useful targets. Do not repeat identical stalled edits.

This is one bounded easy-gain pass, not terminal exhaustion. Further connected semantic/contract research belongs to redirect after current-source commentary. No toolkit changes. One documented missing feature: Zapper input (NES-PERIPHERAL-01), no confirmed toolkit bugs; [toolkit report](toolkit-issues.md). Disk has24+GiB free; all ROM/state/captures local, no archive/publish/delete performed.
