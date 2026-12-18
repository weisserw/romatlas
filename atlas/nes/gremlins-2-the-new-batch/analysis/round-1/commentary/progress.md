# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Pass-001 · round 1 handoff

Current-source readability is complete. The [listing](source/game.asm), [reading copy](reading-after.asm) and [inventory](review.json) cover 33,964 bytes of code, 95,659 bytes of header and other data, and 262,144 bytes of CHR. All 766 scaffold entries have source locations and explanations, including five separately marked unknown intervals totaling 1,465 bytes. No pending classified ranges. Final editorial audit remains pending.

Reviewed 15,713 instructions across the switchable and fixed windows. The source has 545 named routine or block entries and 1,440 other flow labels. [Password checking](source/game.asm#L4587), [sound mixing](source/game.asm#L8143), [the spider encounter](source/game.asm#L18152) and [the actor directory](source/game.asm#L21181) show the local RAM aliases and bank-specific control flow. The directory uses symbolic words tied to the actual target bank. The 1,064 unit records split routines at inventory boundaries. Generic data retains its limits and uncertain meanings in the listing.

[Fresh verification](verification.json) rebuilt byte-for-byte against ROM SHA-256 6c60c79c47797adc26e471a014b0d71fc16382b703a952a486d5c5ca3cf9e199 and the reading copy was refreshed. Source SHA-256 b5ad6312486b910d355e7dac568966ff6843dec46f9e0b602b4f67558fdafa0f. Frozen map and state match pass-001. [Redirect questions](uncertainties.md) cover the copied tails, cleanup jump and closing text. No toolkit issues found. See the [report](../analysis/toolkit-issues.md). No new execution or classification is claimed.

The local [editing notes](../analysis/editor/notes) and related scripts describe this baseline only. Preserve the independent source and review records when carrying work to a new map. The original preparation and editing scripts should not be rerun over later revisions.
