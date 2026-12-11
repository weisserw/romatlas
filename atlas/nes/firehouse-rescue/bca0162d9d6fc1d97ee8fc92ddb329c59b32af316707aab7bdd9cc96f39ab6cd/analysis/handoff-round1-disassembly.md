# Round 1 disassembly handoff

One disassembly pass completed; ROM incomplete. No terminal-exhaustion claim.

ROM classification: 98.82% (64776 / 65552 bytes classified; 776 bytes unknown).

State: [analysis/state.json](state.json). Portable export: [current map](../maps/current.json).
Verified immutable checkpoint: [map](../maps/round1-disassembly-handoff.json),
[byte-identical verification](round1-disassembly-handoff-verification.json),
[generated source](../generated/round1-disassembly-handoff/game.asm).
Map SHA256 d078fdd8ecdd9a34b43dbfdf043944ab5291af5b9d6b36abd82e3550811a67cc.

Scope: fixed CNROM PRG banks[0,1,2,3]; vector-connected discovery, initializer and
frame-handler split-vector contracts, sampled actual opcode fetches, static
connected code8511 bytes; iNES/CHR, text, obvious repeated layouts/palettes and
uniform noncode data.388 evidence annotations. [Per-bank counts](round1-disassembly/classification-summary.json)
and [exact residual20 intervals](round1-disassembly/unknown-complement.json).
Observed opcode-context union2594; execution coverage and Static classification
are separate. Readability/commentary has not run.

Broad progression: natural intro/menu and level1 maze driving; source-bounded
selector RAM049C=1/2/3 plus A initialized levels2/3/4; movement exercised.
Position patch0428=152,0430=104 then down entered cat/tree rescue; ladder moved,
A alignment unresolved. Level4 timed out. Helper-equivalent state7 patches
04B2=7,31=0,27=1 displayed Fire Fighter reward. All patched visits artificial,
not natural completion. [Scenarios](scenarios.json), [exact runtime route/results](round1-disassembly/runtime-route.jsonl),
[game familiarity](gameplay.md), [investigation](investigation.md).

Ready next research: R1-L001 sound modulation indirect selectors/table/code splits;
R1-L002 independently supported OAM/input helper contracts; R1-L003 short residual
headers/boundaries. [Leads](leads.json) contains physical ranges and concrete recipes.
No preexisting leads. Do not reuse default1000 discovery frontier as exhaustion:
NES takes max_instructions, corrected20000 closure completed3288 candidates.

[Toolkit report](toolkit-issues.md): one confirmed documentation/API-validation
issue (input buttons array vs button/pressed; max_instructions vs budget), no blockers;
zero confirmed core/suspected bugs or missing features. Earlier ineffective inputs
are corrected in scenarios. Long-lived exec exits143 worked around with bounded
subprocesses and durable snapshots; no unsaved operation assumed successful.
[Full phase record](progress.md) preserves historical checkpoints and verification.
