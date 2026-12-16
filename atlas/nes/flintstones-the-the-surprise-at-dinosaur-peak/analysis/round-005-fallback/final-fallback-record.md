# Final user-authorized fallback record

The user explicitly authorized this batch-only exception for at most ten remaining physical ROM bytes: verify the exact complement first, then mark the residual bytes generic Data with unknown meaning using Manual provenance. This is a user-directed fallback, not observed or statically proven data. The exception does not extend to other bytes or waive verification, readability or editorial gates.

Fresh preflight found exactly four one-byte ranges, including the iNES header in physical offsets:

| Physical range (half-open) | Physical PRG bank | CPU alias in [12,13,14,15] | Value |
|---|---:|---|---|
| [99892,99893) | 12 | $8624 | $60 |
| [102891,102892) | 12 | $91DB | $60 |
| [107194,107195) | 13 | $A2AA | $60 |
| [107883,107884) | 13 | $A55B | $60 |

Prior ambiguity remains: independent no-op entry, redundant return/epilogue and non-code literal are competing explanations. Terminating predecessors and nearby finite dispatch tables did not discriminate them. Prior evidence and rejection reasoning remain retained in [r004-a review](../redirect/r004-a/rejection-review.md) and [coordinator review](../coordinator-rejection-review.md). Those records describe the previous classification state, not a new proof of Data.

The supported map.annotate API assigned kind Data, provenance Manual and an explicit authorization/uncertainty rationale to exactly these bytes. No semantic label, observed execution or natural reachability was inferred. ROM bytes were unchanged. The map has 393232 classified bytes and zero unclassified bytes: 393228 prior evidence-backed bytes plus four manually assigned bytes. It is not wholly evidence-backed code-versus-data classification.

[Preflight](preflight.json), [annotation requests](annotations.json), [preservation audit](audit.json), [counts](counts.json) and [phase handoff](../handoffs/round-005-fallback-disassembly.md) retain exact evidence. State/export/checkpoint agree; maps/pass-005-user-fallback-verified.json freshly generates a byte-identical rebuild. The final commentary and strict editorial acceptance are recorded separately in the final handoff; this fallback alone does not waive those gates.

Retention only: no archive execution, deletion, publication or toolkit modification is authorized or performed.
