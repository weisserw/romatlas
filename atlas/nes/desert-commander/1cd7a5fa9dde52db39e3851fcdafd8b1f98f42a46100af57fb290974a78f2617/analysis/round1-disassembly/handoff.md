# Round 1 disassembly handoff

Scope: exactly one disassembly pass from unclassified image. Incomplete; commentary and redirect are next, no archive/publication.

ROM classification: 72.10% (189005 / 262160 bytes classified; 73155 bytes unknown).

Checkpoint: [pass-001-handoff](../../maps/pass-001-handoff.json); store [state](../state.json); [verification](../pass-001-handoff-verification.json), ok and byte_identical true. Generated local source: generated/pass-001-handoff/game.asm. Map SHA256 8883835c39b044f2df6b9b156732b3785b1cc9ad91b183ce0c1a61569329bbe4. Input unchanged.

Counts: 8447 code, 180558 non-code, 370 annotated regions; exact per-bank and unknown complement [counts-final.json](counts-final.json). Observed bytes 7,207; remaining supported classifications Static. Runtime 3698 unique physical instruction starts/4779 contextual root records is a separate metric.

Findings: CHR image storage 131,072 bytes; generic maximal uniform PRG runs 49,452; header 16 / vectors 6 / inline dispatch 12; bank-aware executable graph 8,447 bytes. Last tactical batch 1,682 bytes plus 52 byte static connected dispatcher handler slice. Evidence: contexts-all.json, contexts-tactical.json, discovery-final-*.json, discovery-tactical-*.json, uniform-runs.json, dispatch-handlers.json, annotations*.json and RPC ledger. Misaligned inspection decodes are explicitly not code claims.

Gameplay: all five scenario maps naturally visited via select-level.snapshot.json, Down pulses, default forces, bounded 330 frame init. Per-milestone routes/snapshots/visual verification in [scenarios.json](../scenarios.json), primary manual URLs in [gameplay.md](../gameplay.md). First Battle movement and command/statistics menus confirmed. No combat animation or ending claimed. Practical terminal shortcut tried Controller2 customization; $A0 changed1→0, but allocation versus HQ semantics unresolved. Before/after RAM and clean snapshot retained, no arbitrary patches.

Unresolved/deferred leads: derive unit-record positions/HP/victory predicate in banks 12/13 to expose combat/terminal states through supported RAM shortcuts; investigate stream records consumed through$37/$41 and return-address dispatch at 127867; resolve pointer dispatch129055/129098 and source tables/effective low banks; inspect nonuniform unknown PRG after reference/consumer review. Existing static helper contracts are classified without needing natural selector evidence. See [leads](../leads.json) and [investigation](../investigation.md).

Stopping: initial broad easy gains taken; further repeated menus/movement have reduced prospect. Missing tactical state contract and indirect dispatch facts require redirect research. This is not terminal exhaustion. Full current-source commentary remains unperformed.

Toolkit: [NES-001](../toolkit-issues.md), confirmed shared protocol input example versus NES buttons-array schema mismatch and silent release; workaround complete buttons arrays. Toolkit commit c3e02e3ba492b37bf89659e1c60d881bdc57ea42; unchanged. Own RPC-file race fixed locally and process lifecycle interruptions replayed from durable snapshots, not toolkit defects. No evidence cleanup/deletion, ROM assets remain local.
