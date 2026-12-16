# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 in progress

Prepared pass-001-final once and verified it byte-identically. The 609 entries include 281 Code slices and 31 ambiguous intervals. Work in analysis/r1/editor.py and fast.py indexes 35,006 instruction starts, vector targets, calls and direct references. Reuse the static table bounds and bank identities from scan.py with the final review boundaries. No review credit yet. All offsets remain pending until source edits and verification.

First integrated build indexed all 609 entries and 2,188 local units. Source rewrite uses analysis/r1/names.py and write.py, anchored to the frozen instruction bytes and pass-001-final. Converted handler words to actual references and documented alternate starts. The [first verification](../analysis/r1/commentary-first.log) matched the input SHA256. Some branch names look past the end of their loop, and several block summaries understate arithmetic or list structure. Correct these before handoff. The reading copy is not yet refreshed.

## Round 1 handoff · pass-001-final

Current-source readability covered all 609 physical scaffold entries, with 2,189 units in [review.json](review.json). All 35,006 instruction starts across 75,321 code bytes were processed together with 186,295 Data and 152 Text bytes. Every one of the 31 Unknown ranges (392 bytes) retains its raw storage and a boundary explanation. No current-source range deferred. Whole-ROM classification and final editorial acceptance remain separate and incomplete.

[Source](source/game.asm) and [reading copy](reading-after.asm) include symbolic bank services and handler words, state-row and slot indexing, room and CHR transfer fields, messages, title steps, battle columns and occupancy checks, input edges and packet controls. The edits used scripted physical-flow analysis plus manually authored names and explanations in [names.py](../analysis/r1/names.py) and [write.py](../analysis/r1/write.py). These are round-specific editing aids, not a way to carry edits into future rounds. Do not run them over a later source tree. Local counter, mask, dispatch and shared-tail descriptions are mechanical when game intent is unclear. Their conditions describe particular paths, not guarantees for all entries. Refer to [open questions](uncertainties.md) and [the original investigation](../analysis/investigation.md).

The final integrated run of the configured commentary verify command matched original SHA256 14bdedf0795eaa207e9e9346fd506b22d8035a7443779bfd87caeecd61bc408a. Source SHA256 446e819989ba91591479909a00fd585163c7ae72ddeb0b5ffddfcc2ae5af5590. [Verification report](../analysis/r1/commentary-verified.log). The read command then refreshed reading-after.asm. Current map, state and both frozen comparison files agree at a845ea1244d43af83690d8d3305874a32cfc7544934b6a319c081cbde8bc4aa1. No final audit. No new toolkit findings or lead IDs. Existing NES-001 remains applicable.

### Round 1 handoff revision · pass-001-final

Reopened the same source after review identified terse field-only summaries and a secondary path presented as the main effect. Replaced the 39 bare single-field summaries, comparable short indexed and grouped updates and the repeated call-list commentary across all banks. [Path analysis](../analysis/r1/path_notes.py) now bounds the direct path by jumps, returns and inline dispatch and identifies conditional effects separately. Added explicit descriptions for the class limit at file $480A, selection-mask clearing at $54CF, countdown and animation cadence at $15216 and its expiration path at $15228. Other refinements cover both decimal conversions, coordinate packing, signed motion, input grids, unit lists, video packet forms and serial mapper writes. The revised inventory covers 2,190 units within the same 609 entries. No ranges deferred. Mechanical descriptions, reused RAM and selector reachability limits still apply.

[Revised verification](../analysis/r1/commentary-refined.log) supersedes the earlier source digest. The rebuilt ROM still matches 14bdedf0795eaa207e9e9346fd506b22d8035a7443779bfd87caeecd61bc408a. Final source SHA256 c1e6fc2a9b9cc589d5fda667d5dc5b46c8af47e20694fd7ddd93067026d0b554. Reading copy refreshed after verification. Editorial acceptance remains pending.
