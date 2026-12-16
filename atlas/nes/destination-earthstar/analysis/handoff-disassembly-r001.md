# Round1 disassembly handoff

Status: pass finished, ROM incomplete. Scope: verified baseline, bank-aware vector/runtime closure, inspected easy data, representative progression and ending shortcut attempt. No commentary/redirect/archive/publishing run.

ROM classification: 88.10% (57751 / 65552 bytes classified; 7801 bytes unknown).

Checkpoint: analysis/pass-001-final-verification.json; maps/pass-001-final.json; generated/pass-001-final. State/current map validated and saved. Original ROM unchanged; byte-identical rebuild. Readability/commentary pending.

Findings: CNROM fixed PRG [0,1,2,3]; validated vector/control-flow code; header/vectors/data patterns and CHR backing classified. Proven654-byte CHRbank2 upload C1E2..C470 ->RAM0470..06FE, endpoint C1E0=$06FE, full match in5 RAM captures; stored as upload-source Data due documented uploaded-view limitation. Broad earlier Image role corrected. Inputs need buttons array (old button/pressed form silently ignored). Actual cheat unlock and transition evidence confirmed. Artificial stage3/7 active caverns visited; gameplay/source identity kept separate from natural reachability.

Unresolved/deferred: mixed audio code/data and exact dispatch/table extents; remaining short gaps and late routines; final boss/victory contract. Ending patches reached/went beyond final scroll boundary but wrapped stage7->0; no ending claimed. No supported obvious easy gain left without focused redirect contracts; this is productive-phase handoff, not terminal rejection/exhaustion.

Lead IDs: verified R001-VECTORS, R001-PROGRESSION, R001-CHR-UPLOAD; ready R001-SOUND-DISPATCH, R001-RESIDUAL-STRUCTURE; blocked research question R001-ENDING. Recipes and primary evidence analysis/leads.json; progression checklist analysis/scenarios.json; per-bank counts analysis/progress.md / analysis/evidence/r001-classification.json.

Toolkit: NES-001 confirmed input-schema/doc bug; NES-002 documented missing uploaded views. Neither blocks map fidelity. Details analysis/toolkit-issues.md. No toolkit modifications. Evidence174MiB plus84KiB scratch, disk956MiB free at handoff, no cleanup/deletions.
