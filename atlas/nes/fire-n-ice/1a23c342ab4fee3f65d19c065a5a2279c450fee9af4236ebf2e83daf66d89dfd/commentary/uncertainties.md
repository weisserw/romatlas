# Current-source uncertainties — pass004 Manual fallback

All 262160 physical bytes are classified in the internal map, including exactly three user-directed Manual generic Data bytes. Evidence-backed structural classification remains 262157 bytes. The map has zero Unknown bytes; code-versus-literal ambiguity and unknown meaning at the fallback bytes remain unresolved. No reachability or runtime coverage gain follows.

- Physical6037, bank0 CPU9785: a bypassed EA can be an isolated NOP or noncode literal/separator. The preceding jump targets9786; no independent9785 entry is established.
- Physical11105, bank1 CPU8B51: an isolated RTS can be an empty handler or literal60. Two repeated8B51 words are independently accepted as noncode pointer-pattern storage after the six-case span table; its finite consumer does not establish two additional handler cases or an entry at this byte.
- Physical124076, bank15 CPUE49C: an isolated RTS between the complete ring writer and independentE49D reader can be an unused stub or literal separator. Adjacent algorithms do not establish this byte's role.

Source notes preserve exact alternatives. Primary structural evidence: analysis/round3/structural-review.md, data-review.json and primary-decodes.json; prior residual review: analysis/redirect/round2-attempt01/residual-review.md. The user authorized generic Data after the retained bounded inspection; no new entry or consumer evidence is claimed.

Complete fixed arithmetic/task/memory helpers have conditional static input, writable-RAM, mapper and stack contracts, not demonstrated natural callers. In particular E437 is an immediate RTS: staged actor/grid/undo arguments have no further effect there. E438 is a separate ring writer; negative B7 requires an additional caller-stacked data byte, and collision scanning requires a preceding FF terminator. No adapter or natural connection from E437 is inferred. Palette, menu, audio and action lookup identities remain mechanical where full selector domains or game-facing assignments are unresolved. Cooperative continuation requires installed task stack slices and eventual scheduling; cinema continuation additionally requires an actual returning cinema path.

Execution coverage is unchanged; no new runtime replay. These investigated limits are explanatory uncertainty, not pending readability. Prior acceptance remains historical in analysis/round-4/history/commentary-pass-003-pre-fallback; fresh final editorial acceptance is pending. Structural uncertainty remains unchanged.
