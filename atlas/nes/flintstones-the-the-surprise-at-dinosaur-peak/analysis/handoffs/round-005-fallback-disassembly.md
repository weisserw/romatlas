# Round 005 user-directed residual fallback — disassembly handoff

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).
This internal-map count includes four Manual user-directed generic Data bytes; the
prior evidence-backed count remains 393228. These four roles are not structurally
proven, so this is not a claim of wholly evidence-backed structural completion.

Scope: explicit user authorization permits generic Data fallback only when the exact
unclassified complement is at most 10 bytes. Fresh [preflight](../round-005-fallback/preflight.json)
verified exactly four physical one-byte ranges: 99892 (PRG12:$8624), 102891
(PRG12:$91DB), 107194 (PRG13:$A2AA), 107883 (PRG13:$A55B), all $60. CPU aliases
refer to effective physical banks [12,13,14,15]. The <=10-byte gate passed before
any annotation. No research, execution or inferred reachability was added.

Configured supported map.annotate API assigned each exact byte kind Data,
provenance Manual, unknown meaning and an explicit user-directed/not structurally
proven rationale. Prior ambiguity is preserved: no-op entry, redundant return or
non-code literal remain alternatives. Prior [primary review](../redirect/r004-a/rejection-review.md)
and [coordinator review](../coordinator-rejection-review.md) are unchanged.

Authoritative checkpoint: maps/pass-005-user-fallback-verified.json and
generated/pass-005-user-fallback-verified. State and current export match the live
map exactly. [Audit](../round-005-fallback/audit.json) proves every previous region,
including its views and evidence, is unchanged. [Counts](../round-005-fallback/counts.json)
record complete per-bank accounting. Configured map validation and fresh generation
passed; [verification](../pass-005-user-fallback-verified-verification.json) confirms
byte_identical:true. Owned subprocess exited 0; no live runtime remains.

Maintained commentary/source and ROM were unchanged. Next phase must update the
four local source explanations and review accounting for Manual Data and refresh
reading copy plus byte-identical/editorial verification, preserving existing useful
895 semantic entries/3707 labels and review credit. Do not run historical source
reconstruction over final manual edits. Overall editorial completion for this new
baseline is pending that commentary phase. No redirect requested by this override.

Toolkit report unchanged: one confirmed NES-001, zero suspected, zero missing, no
blocker; [toolkit-issues.md](../toolkit-issues.md). Disk before/after: 26 GiB free,
scratch 48 KiB. No ROM/toolkit modification, archive, deletion, cleanup, publication
or external sharing.
