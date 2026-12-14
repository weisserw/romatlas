# Terminal handoff — workflow finished, ROM classification incomplete

ROM classification: 99.99% (65,546 / 65,552 bytes classified; 6 bytes unknown).
This is a justified terminal incomplete outcome of the coordinator workflow,
not whole-ROM completion and not an interrupted or blocked orchestration run.

Round001 ran separate sequential disassembly, commentary and redirect workers.
Final targeted editorial acceptance reused sound review credit and corrected
concrete naming and semantic defects. The current source is readable across all
57 inventory entries and 397 units; final audit and byte-identical verification
passed. No remaining readability backlog is known. Game meanings and mixed data
schemas that remain uncertain are explained mechanically in source and
[uncertainties](../commentary/uncertainties.md).

Final structural checkpoint: `pass-001-reviewed`,
[map](../maps/pass-001-reviewed.json),
[checkpoint verification](pass-001-reviewed-verification.json).
Current map/state identity: SHA256
`d54a7104f9c4d0f788b0b69215bc703ec0b32a8e573524a856b67d0c3147bae8`.
Current readable source: [game.asm](../commentary/source/game.asm),
[symbols](../commentary/source/symbols.inc),
[reading copy](../commentary/reading-after.asm).
[Final audit](../commentary/audit.json),
[editorial assessment](../commentary/editorial-audit.md) and
[coordinator verification](terminal-verification.json) document the acceptance.

Exact residuals, half-open physical offsets including header:

| Physical interval | CPU / physical PRG bank | Remaining uncertainty |
|---|---|---|
| [9472,9473) | $A4F0 / 1 | isolated RTS encoding |
| [10616,10619) | $A968 / 1 | JMP to known constant-return exit |
| [29459,29460) | $F303 / 3 | isolated RTS after tail call |
| [29534,29535) | $F34E / 3 | isolated RTS bypassed by supported jump |

Effective fixed PRG context is [0,1,2,3]. The bytes are code-like but trivial
opcode semantics and adjacency do not establish their structural role. Supported
paths bypass them. Redirect tested localized local-control, encoded-pointer,
audio-dispatch, stack and indexed-read explanations and triaged independent
source opportunities. The [rejection review](redirect/round-001-role-audit/review.md)
and [primary evidence](redirect/round-001-role-audit/residual-evidence.json) were
inspected by the coordinator, including decisive source paths. Negative findings
are localized; no universal live-caller requirement was imposed. No corrected
concrete test or ready lead remains on the present evidence. See the
[coordinator reasoning](coordinator.md). D007's blocked research status records
the unresolved evidence, not an unfinished worker. Do not replay unchanged work.

Reopen only with a concrete discriminating pointer/control-flow/stub-layout
contract, valid instruction-fetch evidence, or a justified corrected inference.
The recorded frontier and original evidence remain available in
[leads](leads.json) and [redirect handoff](handoff-round-001-redirect.md).
Any future classification proposal must undergo disassembly review, full
current-source commentary and redirect under goal.md.

Broad best-effort progression covered natural title/city and artificial road,
shop purchase, capture, stairs, rooftop combat and full ending text. Inputs,
patches, effective context, budgets, failures and durable evidence are retained in
[scenarios](scenarios.json) and [gameplay](gameplay.md). Artificial execution is
not natural reachability or full-game execution coverage. The ending frame was
also visually inspected by the coordinator.

Phase handoffs: [disassembly](handoff-round-001-disassembly.md),
[commentary](handoff-round-001-commentary.md),
[redirect](handoff-round-001-redirect.md),
[final editorial](handoff-final-editorial.md).
History, plans, evidence, checkpoints, frozen source and local assets are retained.
[Toolkit report](toolkit-issues.md): one confirmed input API/documentation bug,
NES-001, with a working full-buttons-array workaround; no blockers.

The archive script's document-selection contract was inspected directly.
[archive-options.json](../archive-options.json) selects additional final Markdown
handoffs/rejection reasoning for preservation. Every unrecognized Markdown file
in analysis/ and commentary/ is accounted for; no disposable scratch Markdown
was found, so omitted_documents is empty. This prepares instructions only.
No toolkit changes, archive execution, cleanup, workspace deletion or publication
were performed. Original input/game.nes remains unchanged. Internal ROM/source/
assets stay local; only the supported ROM-free portable mapping is shareable.
