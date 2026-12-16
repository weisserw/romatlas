# Redirect round001 handoff

**Ready combined batch: R001, R002, R003, R005. Structural map unchanged.**

Input/output checkpoint `pass-001-final`; map/state SHA256 `6d60ea202081e1b95bd3af880687e3f77644af59b55309fadf86b47272b62eeb`. Current-source commentary gate was complete. Actual classification remains **191,043/262,160 (72.87%)**, with **71,117 Unknown bytes /132 intervals**. Redirect accepted zero bytes.

Combined proposals cover **71,113 current unknown bytes:15,238 Code +55,875 Data**. Expected remainder after full independent acceptance is **four bytes**, not an achieved classification count. Persistent [leads](leads.json) preserve prior outcomes and add R005; [metrics](redirect/r001-a01/proposal-metrics.json) and [exact split dispositions](redirect/r001-a01/unknown-dispositions.json) account for every byte of the current unknown complement.

- **R001:13,159 bytes**, bank-aware indirect-handler/call-continuation graph: car update/group/contact/projectile, river script/steering, foot init/update, presentation primary/subdispatch, audio and text dispatch. Review [canonical new instructions](redirect/r001-a01/canonical-new-instructions.json), [combined candidates](redirect/r001-a01/combined-code-candidates.json), [bank/stack contracts](redirect/r001-a01/return-contracts.md) and [alternative instruction views](redirect/r001-a01/instruction-alias-conflicts.json). All proposed code bytes have compatible canonical coverage; preserve existing instruction inventory.
- **R002:31,634 bytes**, audio/resource data. [Seven column containers](redirect/r001-a01/column-containers.json), [eight sprite directories](redirect/r001-a01/sprite-structures.json), [instrument records](redirect/r001-a01/music-instrument-directory.json) and [DMC descriptors](redirect/r001-a01/dmc-descriptors.json) combine independent consumer, origin/length and endpoint constraints. Generic music/spawn metadata is supported without claiming a complete original schema.
- **R003:24,241 bytes**, remaining scene graphics/text/metadata, vectors and fixed lookups. Exact intervals and primary rationale: [combined Data proposals](redirect/r001-a01/combined-data-proposals.json), [data evidence](redirect/r001-a01/data-evidence.md). Old mixed gaps are split around actual code. Generic Data is sufficient after the recorded role/boundary/conflict inspection.
- **R005:2,079 bytes**, bounded helper and stored continuation code: [individual decoded contracts](redirect/r001-a01/residual-decodes.json). Includes five presentation state-machine bodies after a real stack-unwind helper, complete RAM/mapper/sprite/stream helpers and specifically referenced no-op handlers. Structural role is separate from unresolved entry/reachability; independent review may reject individual slices.

**Review corrections first.** Bank3:B431 ends `PLA; PLA; RTS`, so no returning edge to its fallthrough is proposed. Progress dispatch ADA5 has **six words**, ending ADB1; apparent seventhAD60 crosses RTS/LDA bytes. [Explicit exclusion](redirect/r001-a01/excluded-candidates.json) removes its sole two-byte unofficial decode at physicalED70; those bytes are glyph Data. [Corrected table](redirect/r001-a01/presentation-progress-table.json) and raw historical discoveries are retained.

The only unproposed intervals are **42070+1 (A446),42761+2 (A6F9..A6FA),115392+1 (C2B0)**. [Primary local review](redirect/r001-a01/unproposed-four-bytes.json) distinguishes selected neighboring no-op entries from these unanchored RTS bytes. Code versus allocation residue remains ambiguous. No speculative code/fill annotation is proposed. This is a ready-lead handoff, **not terminal incomplete/exhaustion**; a terminal rejection review is therefore not being substituted for independent disassembly.

Connected graphs and independent concrete avenues were investigated together; no known productive continuation was deferred merely as another actor/system. No runtime replay was necessary. Progression checklist reviewed: representative mechanics and ending37 visited; credits39 has documented external143 interruptions; natural credits and full Vigo combat remain unclaimed. Repeating those routes currently has no concrete connection to the four ambiguous bytes. Detailed outcome/frontier: [attempt result](redirect/r001-a01/result.md).

[Immutable checks](redirect/r001-a01/immutable-checks.json) confirm ROM, map/state and maintained source hashes unchanged, including `game.asm`2113697b… and `symbols.inc`3ddec447…. No structural/source/toolkit edits, publication, archive or cleanup. After accepted changes, complete disassembly verification and full current-source commentary before redirect. Final editorial and final completion/export gates remain pending.

Independent mechanical verification, from the workspace root:

```sh
python3 -S analysis/redirect/r001-a01/verify-proposals.py
```

This read-only command checks immutable hashes, exact proposal complements/conflicts, container/sprite constraints and all6,608 canonical instructions through the configured binary. [Saved result](redirect/r001-a01/mechanical-verification.json): `ok=true`; semantic role/entry review remains required. Proposal manifests are `combined-code-candidates.json`, `canonical-new-instructions.json`, `residual-code-proposals.json`, and `combined-data-proposals.json`, all under `analysis/redirect/r001-a01/`. `unknown-dispositions.json` maps them back to the exact current complement. Preserve the commentary snapshot before accepting map changes.
