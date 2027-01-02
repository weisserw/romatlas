# Commentary progress

## C3 on pass-003

Preserved [complete C2 commentary and audit](../analysis/round-2/commentary/) before preparation. The [carry check](../analysis/c3/carry.py) verified frozen maps against their checkpoints, both generated listings, the prior verified assembly hash, layout and local image. All 1,383 previous annotations and their dependencies remain unchanged. Only the nine singletons gained generated comments. Replaced their generic inventory names with local boundary names, checked CPU aliases against physical bank slots and revised the neighboring explanations. Retained source line numbering. All 1,392 regions and 2,556 units independently cover the header, PRG and CHR without holes or overlap. No deferred ranges.

Checked the [reading copy](reading-after.asm) for stretches lacking explanation and direct numeric addresses. The largest groups are register and memory aliases and system jump entries. Reviewed the nine boundaries at lines 2334, 2393, 2527, 6215, 7493, 10499, 13169, 16744 and 23392 against the [R2 checks](../analysis/redirect/r2-placement/review.md). The 32-way movement table has explicit exits for no carry and for the limit. Both skip the extra byte. The planner tables use DispatchInline at 27716–27731, which consumes the saved PC and transfers to the selected handler. See [limits](uncertainties.md).

Clarified the final carry into the descent block address at 15583–15626 and checked the four-word anchor format at 15821–15824. Followed five-byte records from AppendRun at 24428 through DecodeRemoval at 18504 and clarified replacement of the third long color. At 20234–20345 followed both turn probes through their collision and commit paths, adding reverse-turn stage notes. At 22045–22079 distinguished hidden frames from layout selection.

Fresh [verification](verification.json) matched the full input. Source SHA-256 947e66aa12c5b0b4989a96fdc3d0f27ef94742591faecac421ae55156904f2b3. Refreshed reading copy SHA-256 c5d2ad1255f0eac2b832d3a821a71150b3c4fb4d692ffaa7ecffa53e84c41f85. Current-source review complete. Final editorial audit pending.

## Final acceptance

[Editorial review](editorial-audit.md) complete. The [strict audit](audit.json) passed with a [fresh byte-identical rebuild](verification.json) and refreshed reading copy. No pending items.
