# Mario's Time Machine — final handoff for pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Static evidence covers 262,153 bytes. The user authorized the remaining seven as Manual generic Data under the batch-only ten-byte limit. Physical offsets $12CD1, $16968, $16987, $1C585–$1C587 and $1DACF remain ambiguous between possible returns and spacing. The [retained fallback decision](manual-fallback.md) gives the exact complement, bank contexts and limits of the decision. No new evidence resolves C1-returns.

Both map validations and the [checkpoint rebuild](pass-003-verification.json) passed. The [editorial review](../commentary/editorial-audit.md) reconciled all 143 regions and 731 units. The [strict audit](../commentary/audit.json) rebuilt the annotated source byte-for-byte and refreshed the [reading copy](../commentary/reading-after.asm). Gameplay limitations from round 2 still apply. The [archive options](../archive-options.json) preserve the decision and both rejection reviews. No archive or publication took place.

---

## Historical pass-002 decision, superseded for classification and review status

The following record describes the state before the exception. Its current-map and commentary references refer to the snapshots in [pass-002](../maps/pass-002.json) and [round 2](round-2/commentary/).

# Mario's Time Machine — terminal handoff

Round 2 ended after redirect and editorial acceptance. Whole-ROM classification is incomplete.

ROM classification: 100.00% (262153 / 262160 bytes classified; 7 bytes unknown).

The percentage rounds up. Physical counts are 32,099 code and 230,054 data bytes, including header and CHR. Each of 138 classified regions has static evidence. The [bank counts and phase ledger](progress.md) distinguish execution samples from classification. Ordinary inputs reached the museum and first challenge. [Edited scenarios](scenarios.json) reached early and late history, both quiz outcomes, the arena, rescue, newspaper, travel and credits. Natural end-to-end completion was not verified.

## Checkpoint and review

[Pass-002](../maps/pass-002.json) has SHA-256 6ab00596f8221da47d1142e91dda5fa94fcf02f3a7dfe7c5436c9b09e1f27030 and matches the [current map](../maps/current.json) and internal state. Both store and map validation passed. The [generated rebuild](pass-002-verification.json) and [edited source audit](../commentary/audit.json) matched all 262,160 bytes of SHA-256 593d549b75636a7bd549627f1539329c7e37fc4a4ea464eff6575f663092acbf. See the [assembly](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), [editorial review](../commentary/editorial-audit.md) and [limits](../commentary/uncertainties.md).

## Coordinator rejection decision

I accept the [first review](redirect/r1/review.md) and [second review](redirect/r2/review.md) after comparing the [entry and stack evidence](redirect/r1/audit.txt), [alignment controls](redirect/r2/check.txt), [scene targets](p2/scenes.txt) and both sides of each gap in the source. File offsets include the header.

* At $12CD1, $16987 and $1DACF the last iteration, motion reset and rebound transfer respectively preserve their caller's return frame. The transfers bypass each candidate. Branches elsewhere explain the same JMP/RTS sequence, but those branch targets do not establish a rule for emitting unused epilogues here.
* At $16968 the preceding routine already returned. The next setup starts at $A959. The apparent $A958 reference joins two reset instructions. The corrected records still select the same 27 setup targets by directory order, including duplicates.
* At $1C585–$1C587 the preceding return at $C574 balances the wrapper. No individual byte or subset has an independently selected role. The adjacent targeted return at $E731 elsewhere demonstrates why a run of this opcode can be code. The mixed alignment of nearby wrappers also leaves intentional spacing possible.

The matches in speech and across instructions do not establish pointer use. The producer review addresses known indirect and stacked continuations without treating natural entry as mandatory. Neither a layout rule nor a separate supported stub contract distinguishes the five sites. Forced entry would behave identically under both interpretations. There is no remaining actionable test on these premises. Reopen C1-returns if an independent address producer or layout convention distinguishes a site. C1-scenes is applied and C1-quiz verified under edits. The [lead ledger](leads.json) has no ready work. No toolkit issues found. See the local [report](toolkit-issues.md).

All source, captures and state remain local. Archive selection is recorded in archive-options.json. No archive or publication was performed.
