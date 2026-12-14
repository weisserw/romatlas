# Terminal handoff — justified incomplete

The coordinator workflow has reached its documented terminal incomplete handoff after three sequential disassembly/commentary/redirect rounds, a corrected rejection review, independent coordinator assessment and final editorial acceptance. No required phase is interrupted or blocked. Whole-ROM classification is NOT complete.

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

The rounded percentage conceals two Unknown bytes: physical $00CE09 (CPU $8DF9) and $00DEEB (CPU $9EDB), effective physical PRG banks [6,7,14,15]. Each is $60, but opcode shape and orphan placement do not independently establish a routine, and absence of an entry does not establish data. PRG06 has 8190 classified bytes and two unknown; all other physical PRG banks, the header and CHR storage are classified. Totals: code22114, data108972, image131072. Execution and natural progression coverage remain separate.

## Evidence and stopping rationale

The initial residual review missed an internal indirect call because it inspected only region-start opcodes. The coordinator returned that concrete defect to redirect. The corrected review decoded all10119 accepted instruction views, inspected20 indirect jumps and257 stack operations, actual three rooted script domains and supported return producers. It did not require natural callers or infer data from missing edges. Neither residual has an independently supported return identity or noncode format; no useful concrete next test remains. This is sound terminal incompleteness, not a tool blocker. Preserve the initial review and correction as investigation history.

- [Coordinator assessment](coordinator-review.md), including decisive source inspection and acceptance.
- [Corrected rejection review](redirect/round03-a02/findings.md), [full instruction inventory](redirect/round03-a02/instruction-inventory.json), [actual scripts](redirect/round03-a02/script-records.json).
- [Earlier review](redirect/round03-a01/findings.md), superseded only where corrected.
- [Exact counts and per-bank complement](evidence/round03/counts.json), [lead outcomes](leads.json), [investigation history](investigation.md).

Reopen a residual if independently supported indirect/return construction identifies it, or an independent noncode format includes the exact cell. Do not replay unchanged arbitrary-PC/gameplay tests or weaken evidence standards. No ongoing experiment or background research remains necessary for this handoff.

## Current source and verification

Final source is local at commentary/source/game.asm; commentary/reading-after.asm is its refreshed reading copy. Final editorial acceptance reuses valid prior review and repairs concrete naming/prose/reference defects. All9905 inventory records and1849 meaningful units are reviewed;11137 embedded unit references point to the same reviewed inventory records. Unknown meanings have mechanical explanations and explicit uncertainty. No classified-source readability backlog remains.

- [Final editorial handoff](handoffs/final-editorial.md) and [editorial findings](../commentary/editorial-audit.md).
- [Fresh final audit](../commentary/audit.json): ok, byte-identical and editorial acceptance true; [verification](../commentary/verification.json).
- [Final coordinator verification](terminal-verification.json), including fresh internal/portable-map validation and exact current hashes.
- Final structural checkpoint: maps/pass-003.json and generated/pass-003, verified by [pass003 verification](pass-003-verification.json).
- ROM SHA256 remains3a97304139811404f0358fb2fbb904b252658630f56cf32753ddbbcca264b2fb. State/current/checkpoint SHA2565b9357525e35ae6f54f0f3193d3b221b67b45ad64779a668df91b96d612020cd.
- Final source SHA25638b707ad682c1d836eba094efc68be1e7f0aa6a4f1a166254aecef249257ecb7.

All phase summaries, checkpoints, consumed/produced leads and outcomes are retained in [progress](progress.md) and [handoffs](handoffs/round03-disassembly.md). Earlier commentary trees and the pre-editorial checkpoint remain local. Representative natural entrance/inventory and artificial later-room/final-boss/ending routes are preserved in [scenarios](scenarios.json) and [gameplay notes](gameplay.md). Natural victory/rescue and a sustained rooftop visit remain unproven; no compatibility claim follows.

## Archive preparation and restrictions

[archive-options.json](../archive-options.json) explicitly selects additional final findings/handoffs/history. [Document accounting](archive-selection.md) applies the inspected scripts/archive.py contract and accounts for every applicable Markdown path. Only duplicate historical instruction copies are omitted; no final conclusion or handoff is omitted. These files prepare choices only: no archive execution, publication or cleanup occurred.

ROM, restored source/assets, checkpoints, internal maps/state and traces remain local. Only the supported ROM-free portable map is a sharing deliverable. Do not publish internal state as a portable map. No commercial assets were downloaded; no toolkit edit/build substitution, workspace deletion or broad commit was performed.

Toolkit: [NES-001](toolkit-issues.md) is the existing nonblocking confirmed controller documentation/API mismatch; use buttons arrays and explicit release. No new toolkit issues or missing features arose at final acceptance. Structural incompleteness is not a toolkit bug.
