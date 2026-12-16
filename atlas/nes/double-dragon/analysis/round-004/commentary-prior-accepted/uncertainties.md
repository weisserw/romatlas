# Commentary uncertainties — ROUND003

The entire accepted ROUND002 record is preserved at `analysis/round-003/commentary-prior-accepted/uncertainties.md`; ROUND001 history remains at its previous preserved path. The current source explains all classified ranges. Unresolved meanings below are not deferred readability work.

## Resolved dependencies

R2-COM-CINEMATIC-HELPER: file $00B87C..$00B89E, CPU $B86C, effective banks [4,5,14,15], is the RAM-only returning position-gate helper `AdvanceCinematicAtPositionGates`. Phase latches when Y<$50; subsequent X>=$90 advances low-seven-bit state. Its caller now uses the descriptive source target rather than an unresolved alias. Natural cinematic selection remains separate.

R2-COM-ACTION-HELPER: file $01BA25..$01BA60, CPU $BA15, effective [12,13,14,15], is `TryLinkedTimedAction`. Player states five/six and contact-source nibble equality gate the transition; the sixteen-byte table at file $01BA60..$01BA70 is bounded by AND $0F. Carry distinguishes application from rejection. Following descriptor bytes are outside that table.

R2-COM-SPAWN-DELAY: disassembly reconciled D350 to `SpawnRowActivationDelays`. Four bytes are selected by masked row 0..3 and stored to $AA, named `ObjectFrameDuration` in the shared actor field vocabulary. This field serves as the activation countdown in state one. No classification or extent change occurred in commentary.

All 47 prior call-return frontiers and six direct roots were closed in the accepted disassembly batch. Source now explains the actual metadata wrapper bank restore, stage geometry carry returns, contact responses, score/experience helpers, audio RAM-write dependency and startup fill bounds. Static structure is separate from natural reachability. Primary contracts: `analysis/round-003/review.md`, `review-checks.json`, `frontier-check.json`, and immutable `analysis/redirect/r002-a/` artifacts.

## Concrete next redirect questions

- Footer layout: file $003FFB..$00400A and the corresponding fifteen-byte ranges at +$4000 through bank pair six remain Unknown (105 bytes total). Seven upper-alias reset entries explain only three-byte INC instructions at file $003FF8 + n*$4000, CPU $FFE8. Under MMC1 mode 2, INC resets the mapper and the next $FFEB fetch comes from the known fixed suffix. This does not classify the fifteen physical $EA bytes or prove lower $BFE8 bootstrap/natural entry. Inspect exact repeated footer layout, independent entry targets and reachable bank-mode contracts to distinguish padding from a slide; do not inherit the upper-alias proof for the lower alias. The bank-one artificial probe tested mechanics only.
- Audio container: `ResetAudioEngine` installs STA $40xx/RTS at RAM $07B9; returning audio paths and stream commands are explained. The large residual file $014774..$016010 remains outside accepted instruction/field boundaries. Start with existing request/stream/instrument pointer consumers and their finite selector contracts, then inspect immediate container boundaries and code conflicts. Known sound-call reachability is not required for generic non-code, but a raw export gap alone is insufficient.
- Actor graphics/pose containers: residual bank six file $00C010..$00E010 and bank-seven $00E010..$00FD01 remain structurally unresolved. `QueueActorForDrawing`/`EmitActorMetasprite` expose banked pose pointers and selector changes. Follow grounded entry words and record terminators/counts before expanding a specific schema; classify independently supported generic remainder where local non-code/boundary evidence suffices. Keep the already accepted bank-eleven pose offsets distinct from these residual containers.
- Terrain containers: `ResolveTerrainTileRow` consumes four-byte cell descriptors at banked CPU $8000, resolving tile and attribute pointers; its source view is selected by `ResolveStageBackgroundTables`. Substantial bank-zero/one residuals remain (exact complement in `analysis/round-003/unknown.json`). Derive finite cell-map/page selectors and independent record endpoints from these consumers, inspect immediate bytes and code conflicts, then narrow the claim. Do not require original art identities or dynamic coverage of every cell.

These are bounded structural questions for redirect, not commentary classification proposals or a terminal exhaustion decision. Retain earlier failed-premise histories and reopen only a corrected inference or a useful independent constraint, as required by evidence-policy.md.

## Meaning limits retained

Scene identities, coordinate-axis units, complete pose/frame domains and original internal contact-array subdivisions remain tentative. Generic contact and pose containers have explicit independent code boundaries and full-byte inspection evidence without invented per-array schemas. Presentation streams are bounded by exact cursor/terminator rules; selector 13 and invalid stage-four/section-one override are not inferred. The $FFFF boundary equality case remains exceptional. Palette pointer widths partition the accepted color container; score-award pairs do not establish every possible score selector. Text punctuation mechanically overlaps pointer bytes without implying separate original arrays.

Natural boss defeat/victory and the original RAM-preserving warm-reset route remain unproved; artificial ending/footer experiments retain their explicit provenance. No full hardware or game compatibility claim follows. Final editorial audit/acceptance remains pending.
