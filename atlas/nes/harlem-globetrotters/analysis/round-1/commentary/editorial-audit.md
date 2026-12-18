# Editorial acceptance · pass-001

The [review inventory](review.json) covers the complete physical image, including six unresolved bytes. Prior review was retained across unchanged ranges. The internal state and current map match their frozen copies. The [redirect investigation](../analysis/redirect/r1-boundaries/handoff.md) and [coordinator review](../analysis/coordinator-review.md) support retaining all six local uncertainty notes.

## Findings and changes

* [Pitch decoding](source/game.asm#L14659) uses twelve descending words at $E2A6–$E2BD. The next instruction begins at $E2BE. Upper-nibble values above eleven would spill into code. The source now spells out all twelve words and explains how the low nibble combines with the voice bias.
* [Sample playback](source/game.asm#L16225) advances the pointer before testing $BFF0. Selectors 1–4 can read $BFC4–$BFEF of the startup copies on pages 1–4. The continuation preserves the pointer and waits for another end-address match. The [five descriptors](source/game.asm#L16338) show the start and end page for each range. Selector 4 ends at $8D1F exclusive on page 5. These potential reads leave the startup code classification intact.
* [Sound dispatch](source/game.asm#L15063) has 24 contiguous words pointing to headers with software voice below six and hardware channel below four. The following word would be $0500. Three bytes before the first supported stream remain unexplained. The comparison with 100 limits the selector without establishing that many records.
* The pitch decoder now names its period and bias scratch bytes. The mixer setup uses the same pointer aliases as its consumer. A separate countdown names the scored ball's fifteen updates where the same RAM byte holds a sample endpoint during playback.
* Direct transfers and non-immediate memory operands use symbols. The definition check included numerical suffixes on descriptive names. The retained numbers identify bank, asset, group or player indices. Reviewed names distinguish the opening and court views at shared CPU addresses. The [remaining limits](uncertainties.md) concern meanings and reachability, with no pending classified-source review.

## Acceptance evidence

[Fresh comparison](verification.json), [editorial audit](audit.json) and [reading copy](reading-after.asm) apply to this source revision. The review accounts for 754 physical entries and 975 unit records. The editorial verdict covers current-source readability and rebuild fidelity. Structural classification is incomplete with six bytes unknown.
