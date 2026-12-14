# Round001 commentary handoff — current-source complete

Completed full current-source readability, including all original backlog.
[Source](../commentary/source/game.asm), [symbols](../commentary/source/symbols.inc),
[reading-after](../commentary/reading-after.asm),
[review inventory](../commentary/review.json): 57/57 physical entries reviewed,
397 routine/control/data units, 1,206 labels, zero numeric branch/call operands.
No remaining readability ranges. Frozen before/ and phase-1 artifacts preserved.

Covered video transfer/NMI, reset/title/legal/voice, city, road traffic/ghosts,
shop buy/sell, capture beam/trap/reward flow, stairs/history/floor events,
rooftop combat/meter/terminal flow, audio interpreters, decimal and motion helpers;
all data/CHR/unknown spans have boundary/format or honest uncertainty notes.
Examples: inclusive decimal width and carry/clamp contracts, mode-specific aliases
for reused RAM, OAM field symbols, delayed three-member stair command ring,
integer aimed-projectile stepping and unusual audio/NMI/counter stack contracts.
Consumer anchors within binary data provide local labels without inventing all
record extents or original game meanings.

Input/output structural checkpoint unchanged: maps/pass-001-reviewed.json,
generated/pass-001-reviewed, analysis/state.json, maps/current.json;
map/state SHA256 d54a7104f9c4d0f788b0b69215bc703ec0b32a8e573524a856b67d0c3147bae8.
[Fresh supported verification](../commentary/verification.json) byte_identical=true;
reading copy refreshed after the final source edit. game.asm SHA256
692d87fd1740bc415bf99ea5b49475a33066d12e6f92fea139e31d7cdf71e9cc.
[Coverage/hashes](round-001/commentary-coverage.json) includes source/ROM/map identity.

Classification remains incomplete: 65,546/65,552 classified, six unknown bytes at
[9472,9473), [10616,10619), [29459,29460), [29534,29535).
Three isolated RTS encodings and JMP $A9C3 remain ambiguous code/data; D007's
alternate-entry/static-contract review is still the structural redirect question.
Supported paths bypass those bytes; a live caller is not universally required.
No new classification proposal or runtime/reachability claim from commentary.

[Uncertainties](../commentary/uncertainties.md) also records road bonus/service-counter
meaning, some special-building animation semantics, mixed data schemas, mode RAM
reuse and carry/stack caveats. Established mechanics are explained despite those
semantic limits. Full hardware/game compatibility and natural-win coverage are
not claimed. Final editorial_audit remains pending; no terminal audit performed.
Toolkit: inherited one confirmed bug NES-001, no new issue or blocker; see
[report](toolkit-issues.md). No toolkit edits, redirect, archive, publication or
deletion. Input ROM unchanged; source/assets remain local.
