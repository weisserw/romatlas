# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

The page-tail masks, two-byte alternating pattern after the hit delay, exact song boundaries and ownership of individual graphics remain unresolved. No new conflicting instruction boundary appeared when matching the direct targets, handler directories and local table references. See [phase-one investigation](../analysis/investigation.md) for boundary checks and the seven inferred terminal returns. The named tails retain that inference without implying a caller. Type names and some flags describe mechanical behavior. In particular, a launch or a meter change does not establish a particular story character.

### Questions for redirect

- Does a plus token ever execute in buffered dialogue? Compare TestFastNumber with TestSlowNumber. The buffered path saves the text pointer, then SplitDecimal overwrites its low byte and this path has no local restore. Inspect reachable string records for plus, check their preceding glyphs and pace switch, then sample the existing dialogue route with a fresh A edge before that token if present. Watch the text word and stack pointer across the conversion. This is a conditional question, with no claim of a live fault.
- Does any naturally selected setup reach the late branches documented in [scenarios](../analysis/scenarios.json)? MoveMapCursor and FindMapSelection gate the five-byte records on two status bytes. Compare their current values with the parallel masks after a completed mission before trying another route. Static dispatch and edited playback leave natural selection open.
- The rendering and object loops use fields three through seven differently by type. The background update code treats the coordinate fields as PPU destinations in column mode. Packed map and collision formats are documented from consumers. No exact interpretation of every script value, content label or gameplay outcome follows.

## Final disposition after redirect

The [script and replay checks](../analysis/redirect/r1-check/review.md) close the two active questions as far as the present source permits.

- The complete script walk found 74 dialogue commands. The strings they select and the name fields contain no plus. The buffered path does push the cursor and alias the low byte to a decimal digit. There is no established ordinary entry with this token. No claim of an observed runtime failure follows.
- Reset flags allow markers 0, 3 and 7. The eleven successive success updates can clear all marker bits, conditional on successful missions and sufficient time. This supports the final briefing and launch path without demonstrating a controller-only campaign. A replay with edited Continue bytes reached the final launch. Edited loss also reached the game-over dialogue. Neither changes the historical execution coverage.
- Two text-directory words point to irregular page tails. No script dialogue command selects those positions. The Game Over cursor advances past its terminator, which accounts for the boundary value. The tail roles remain open, as do exact song and tile ownership and possible live entry at the seven inferred trailing returns. No contradictory boundary or missing classification emerged.
