# Current-source uncertainties — pass-003

Readability is complete for the classified source; unresolved meanings are localized in the source units and do not imply skipped ranges. Whole-ROM classification remains incomplete: 262157/262160 bytes, exactly three Unknown bytes despite rounding to100.00%.

- Physical6037, bank0 CPU9785: a bypassed EA can be an isolated NOP or noncode literal/separator. The preceding jump targets9786; no independent9785 entry is established.
- Physical11105, bank1 CPU8B51: an isolated RTS can be an empty handler or literal60. Two repeated8B51 words are independently accepted as noncode pointer-pattern storage after the six-case span table; its finite consumer does not establish two additional handler cases or an entry at this byte.
- Physical124076, bank15 CPUE49C: an isolated RTS between the complete ring writer and independentE49D reader can be an unused stub or literal separator. Adjacent algorithms do not establish this byte's role.

Source notes preserve exact alternatives. Primary structural evidence: analysis/round3/structural-review.md, data-review.json and primary-decodes.json; prior residual review: analysis/redirect/round2-attempt01/residual-review.md. No classification change or arbitrary CPU forcing is proposed here.

Complete fixed arithmetic/task/memory helpers have conditional static input, writable-RAM, mapper and stack contracts, not demonstrated natural callers. In particular E437 is an immediate RTS: staged actor/grid/undo arguments have no further effect there. E438 is a separate ring writer; negative B7 requires an additional caller-stacked data byte, and collision scanning requires a preceding FF terminator. No adapter or natural connection from E437 is inferred. Palette, menu, audio and action lookup identities remain mechanical where full selector domains or game-facing assignments are unresolved. Cooperative continuation requires installed task stack slices and eventual scheduling; cinema continuation additionally requires an actual returning cinema path.

Execution coverage is unchanged; no new runtime replay. These investigated limits are explanatory uncertainty, not pending readability. Final editorial acceptance is recorded in editorial-audit.md; the supported audit result is commentary/audit.json. Structural uncertainty remains unchanged.
