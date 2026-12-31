# Round 2 disassembly · incomplete

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

[pass-001](../maps/pass-001.json) → [state](state.json), [export](../maps/current.json) and [pass-002](../maps/pass-002.json) SHA-256 baed61d285c0e3433ec638899f19252e54ea344d66db8e0edc8477b1879c1216. map.validate succeeded. [Generated assembly](../generated/pass-002/game.asm) SHA-256 2a4febb60e02c02246a15859274f14f6c640785d83f4f33a19dc08da589e69aa. [Verified byte-identical](pass-002-verification.json) to unchanged ROM 70a5fd4daea08f463ef772a5d63fe537d5242077120f1c302972c86c73eea2e5.

[Per-bank evidence](investigation.md#round-2-disassembly--pass-002), [leads](leads.json), [cuts](d2/apply.py). D1-remnant, D1-OAM and D1-tail verified for 5,973 new bytes plus five earlier screen-prefix corrections. 860 annotations, 30,064 Code (7,873 Observed, 22,191 Static), 232,094 other classified. Reused [gameplay](gameplay.md) and [scenarios](scenarios.json) through final boss and ending. No new execution. [No toolkit issues found](toolkit-issues.md). Free 20 GiB, scratch 115 MiB.

Commentary should reconcile prior reading copy with new Old and Copy regions, six screen calls and PackedEnvelopes. [Redirect analysis](redirect/r1-fragments/handoff.md) gives context and limits. Displaced calls may resolve to unrelated current locations. No ready leads. File $6EEA and D1-return $18C51 remain ambiguous single $60 bytes pending independent alignment or exit evidence. Rounded percentage does not establish completion.
