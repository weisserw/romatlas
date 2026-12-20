# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Round 1 drafting checkpoint. Reviewed compact instruction and reference listings across all four windows against the pass-001 gameplay notes. Drafts in analysis/c1/notes, ram and tables. Source integration and verification still pending throughout. No map changes.

## Round 1 handoff

Current-source readability complete on pass-001. The four AxROM windows, header, fixed bridges and vectors are covered. The review retains all 576 scaffold entries, with 877 reviewed slices for 640 distinct named units across provenance boundaries. Source and operand review includes all 12,240 instructions. No unknown bytes or deferred source ranges. The final editorial audit remains pending.

The first integrated version and the subsequent symbolic-vector version rebuilt byte-identically. After the last naming edits and location checks, commentary.py verify returned byte_identical true for SHA256 9df35978b97053c8209b5933d37a6879206cd0106b68b60b4f104efe755a117d. The [report](verification.json) covers assembly SHA256 0d772424de6b2151d44e86f0d2e11fb8659fc53aafa4299ade747b8b3d201e35. commentary.py read refreshed [reading-after.asm](reading-after.asm). See [handoff](../analysis/c1/handoff.md) and [uncertainties](uncertainties.md). Maintain source/game.asm directly. The draft scripts under analysis/c1 document this initial integration only and should not be replayed over later edits.

## Final editorial acceptance for pass-001

[Editorial review](editorial-audit.md) complete across all current source. Incorporated R1-surface and R1-gate, renamed the course threshold branch and clarified packed transfer bounds, deductions and score resets without shifting source lines. [Open questions](uncertainties.md) remain about intent, natural reachability and some data meanings. No deferred ranges or structural changes.

The final [audit](audit.json) accepted 576 regions and 877 unit slices, verified the rebuilt ROM byte for byte against SHA256 9df35978b97053c8209b5933d37a6879206cd0106b68b60b4f104efe755a117d and refreshed [reading-after.asm](reading-after.asm). Accepted game.asm SHA256 1abda69642ccbeefd734d5a3debdbb136c854fac5fee566431de8bb9a30151b9.
