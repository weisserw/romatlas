# Final handoff — complete classification with authorized Manual fallback

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).
This comprises 393228 prior evidence-backed bytes and four user-directed Manual
Data bytes. Their code-versus-data role and meaning remain unproven; this is not
wholly evidence-backed structural classification. Code accounts for 53499 bytes;
other classified bytes account for 339733. No full hardware/game compatibility
claim follows.

The user explicitly authorized this batch-only fallback for at most ten residual
physical bytes. Fresh preflight verified exactly four one-byte ranges before any
annotations: [99892,99893), [102891,102892), [107194,107195), [107883,107884).
All contain $60; their CPU aliases in physical bank context [12,13,14,15] are
PRG12:$8624/$91DB and PRG13:$A2AA/$A55B. Supported map.annotate assigned generic
Data, Manual provenance and explicit uncertainty. No-op entry, redundant return
and non-code literal remain competing interpretations. No observed execution,
natural reachability or new structural proof was claimed. See the retained
[final fallback record](round-005-fallback/final-fallback-record.md),
[preflight](round-005-fallback/preflight.json) and
[disassembly handoff](handoffs/round-005-fallback-disassembly.md).
Prior rejection reasoning and evidence remain unchanged; the old terminal outcome
is preserved in [the previous handoff](pre-fallback-terminal/final-handoff.md).
The authorized exception supersedes its four unclassified bytes only.

Authoritative checkpoint: maps/pass-005-user-fallback-verified.json and
generated/pass-005-user-fallback-verified. State/export/checkpoint and commentary
baseline/state/source mapping agree. Map/store validation passed and a fresh
checkpoint rebuilt byte-identically. All previous map regions, views and evidence
were preserved exactly. Input/game.nes remains SHA256
707f6affd38d066519b3b81de27277980fba053e100d17e6485ab092f9da7189.

Current maintained assembly is commentary/source/game.asm and symbols.inc;
commentary/reading-after.asm is refreshed. Full current-source readability and
final substantive editorial review are complete, reusing valid prior review credit.
The strict configured audit passed 1495 physical records and 1828 unit records,
editorial_audit:true and fresh byte_identical:true. All 895 semantic entries and
3707 labels remain; only twelve source comment lines changed for the fallback.
The physical inventory is reconciled with the new map. The entire prior commentary
is retained in analysis/round-005/commentary-history-pass004. Do not run historical
source reconstruction recipes over maintained final source. See the
[final commentary handoff](handoffs/round-005-final-commentary.md),
[editorial checkpoint](round-005/commentary/final-editorial-checkpoint.json),
commentary/editorial-audit.md and [coordinator verification](final-verification.json).
No readability, editorial or verification work remains pending.

Gameplay evidence, artificial/natural execution distinctions, physical aliases and
bank contracts remain in scenarios.json and historical phase records. Actor,
resource, selector, script/stack and natural-terminal uncertainties retain useful
mechanical explanations; the fallback does not resolve them. No new redirect
research was performed under this explicit instruction. There are no other blockers.
Toolkit report remains one confirmed NES-001 bug, zero suspected bugs, zero missing
features and no blocker; [toolkit-issues.md](toolkit-issues.md).

Archive preparation only: archive-options.json explicitly selects final conclusions,
handoffs, the fallback record and retained investigation/commentary history, and
accounts for every unrecognized Markdown path under the inspected archive.py contract.
Only duplicate historical instruction scaffolds are omitted. No archive, deletion,
cleanup, publication, toolkit modification or external sharing was performed.
The workflow is complete under the explicit Manual fallback authorization.
