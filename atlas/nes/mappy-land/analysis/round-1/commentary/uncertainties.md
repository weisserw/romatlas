# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 · PRG 14, file $1CD71

Compare CPU $CD27–61 and $DCB2–EB. Both restore saved flags before a vertical adjustment, optionally reverse the movement request at a counter threshold of two, call $CE0D, pull the caller's return and jump to the appropriate sprite path. The second variant goes straight into the next horizontal handler after its jump. In the first, $60 sits between that jump and an independently targeted jump. The analogous routine explains the stack contract but does not settle whether $60 was a redundant return or a boundary byte. Check other stack-discard exits and any independent entry evidence in redirect. The listing keeps the single byte opaque.

## Interpretation limits

- The stage resources have a common directory, compressed column decoder and terrain overlay. The boundary between a final sentinel and uniform FF tail is uncertain. Bank twelve also interleaves sprite, terrain and parameter data. Table operands identify the consumers without guessing every intervening split.
- The eight audio voices have a stable record layout and event parser. The precise musical purpose of each cue, undocumented command combinations and track boundaries remain open.
- The actor arrays change roles for ground motion, flight, item reactions and score display. Names such as balloon, swing and patrol describe the apparent mechanics. Exact cast identities, artistic intent, some timer uses and which reactions occur naturally remain uncertain.
- The fallback column at CPU $B66A is referenced by immediate low/high pairs in the player and enemy terrain probes. Its final nibble is seven. This refines the local explanation of already classified data without changing the map.

## Round 1 · final disposition

[Redirect's comparison](../analysis/redirect/r1-cd61/handoff.md) found that the mirrored obstruction branches enter at the JMP, excluding the preceding byte. The opposite direction's RTS completes a facing update. Other adjacent returns have independent flow, including the empty input hook called by both interrupts. The isolated byte at file $1CD71 remains unknown. There is no pending editorial action. The four bytes after the effect dispatch words include a two-byte expiry cell and two zero bytes whose purpose is unclear. The five position slots after the stage item update words establish no use of the three additional selectors for placement.
