# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 working record

Verified frozen baseline from pass-001, 989 regions. Inspected all instruction sequences and data boundaries. The local [editorial inputs](../analysis/edition/) cover routine and branch identities, mechanisms, structures, known RAM roles and aliases. Source integration and verification pending for the entire physical range [0,98320). No structural lead IDs. The local helper uses header-relative PRG indices internally. Inventory offsets include the header.

## Round 1 completed on pass-001

The [buildable listing](source/game.asm) covers the entire image. The 14,585 instructions include 689 named routine, entry and mechanism anchors plus 1,404 named branch targets. The other 197 regions contain data, inline operands, image groups and padding. [Inventory](review.json) splits units at evidence boundaries. Independent concatenation of the 1,397 reviewed records covers [0,98320) exactly, with 989 reviewed scaffold regions and no pending range.

The [fielding search](source/game.asm#L1991) projects an intercept and minimizes twice the depth difference plus lateral difference. The engine uses distinct coordinate formats for the plate and the field. The [NMI](source/game.asm#L17608) replays a counted queue and temporarily maps audio. [Pointer calls](source/game.asm#L18197) skip only their embedded word. The [series limit](source/game.asm#L19310) checks nine games in solo mode or a four-win count in multiplayer.

Final checks corrected screen-copy aliases when PRG zero replaces PRG four, distinguished control records from the chosen fielder during pointer swaps, checked cue names against the request stores, and preserved aliasing at the end of the audio request area. Branch labels were checked against decoded targets and address-like definitions were checked separately. [Limits](uncertainties.md) include static-only helpers and tentative display roles. No deferred readability range or unresolved structural lead.

[Fresh verification](verification.json), [reading copy](reading-after.asm) and [final audit](audit.json) succeeded. The reading copy differs only by its three wrapper lines. Buildable source SHA-256 is 4004333181ff0773c45e0d3c2e77c1664f1290c48add0dd62bbae92ad9747fe6. The frozen map and state still match the current files. Local editorial inputs under analysis/edition document the first edition. Do not rerun them over later source edits.

## Round 1 acceptance follow-up · pass-001

Resolved both [redirect clarifications](../analysis/redirect/r1-crosscheck/findings.md). [Ball setup](source/game.asm#L11576) falls into the state-two entry, which stores three. The first fair landing posts a signal without text. [SetResultFlags and ClearResultFlags](source/game.asm#L19683) replace the former StartResultQuartet and StopResultQuartet names. Three requests enter the normal scan. The fourth write aliases the first owner byte. Nearby comments and [review summaries](review.json) now distinguish flag writes from playback.

Line positions and coverage stayed fixed. The [pre-redirect source and reports](../analysis/edition/pre-redirect/) retain the previous edition. [Verification](verification.json), [reading refresh](reading-after.asm) and [audit](audit.json) passed for the revised listing, 989 regions and 1,397 review units. Source SHA-256 e8b2c93fd27ad2d5c25c3072dc04602a8d23849fe57bd1baf118d223d04b6587. Reading copy SHA-256 b73bf9a88bc73078a20d6f587786ec7244cc26751fb63424e1363b4dfad00de1. No deferred editorial work.
