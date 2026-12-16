# Round 1 disassembly handoff

Status: completed single disassembly pass; ROM incomplete.

ROM classification: 69.45% (182077 / 262160 bytes classified; 80083 bytes unknown).

Kinds: {'Data': 31179, 'Code': 13055, 'Text': 6771, 'Image': 131072}. 5775 classified regions; 517 unknown gaps/ranges. Exact per-bank and physical residuals: ../classification-round-001.json / ../unknown-round-001.json.

Checkpoint: pass-005; ../pass-005-verification.json confirms byte-identical; ../../maps/pass-005.json frozen; ../../maps/current.json portable mapping; ../state.json internal store. Configured ROM/binary unchanged. Current generated source ../../generated/pass-005/game.asm awaits full commentary review.

Evidence: startup vector/direct-callee static closure; ../evidence/gameplay5-closure.json final connected batch; prior closure records preserved; ../evidence/live-rpc.jsonl exact input/patch route. Physical offsets include16-byte header; contexts effective8KiB PRG banks.

Gameplay: natural New York/Novice driving/retirement; artificial free F1, Hawaii Super A, F1 promotion/shop/Brazil/Qualify option. Ending not visited. ../scenarios.json has complete checklist, press/release budgets, patches and snapshots. Last-GP F9 hypothesis failed; championship stage/result contract remains lead R1-D03. No terminal exhaustion claim.

Next: commentary reviews all current classified source, then redirect investigates R1-D01..D05. Inline-dispatch consumer E015→E155 and bank-context contracts are strongest structural leads. No additional disassembly pending inside this phase; follow research proposals in next sequential round.

Toolkit: one confirmed NES-001 docs/API input-validation bug, zero suspected/missing-feature findings, no blockers; ../toolkit-issues.md. Workaround full held buttons array. No toolkit changes or archive/cleanup/publish.
