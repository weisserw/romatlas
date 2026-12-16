# Commentary round 1

The pass-001 source is reviewed across all 65,552 file bytes. The inventory retains all 158 original regions, including three unknown intervals, with 431 reviewed units. The code review covers 25,943 bytes and 11,871 instructions. No current-source readability ranges are deferred. That first review preceded the redirect findings and final audit.

The source names direct control flow, RAM roles, hardware, key masks, state constants, team and sound directories, and the field and runner layouts. State, audio-return and interrupt tables now assemble from symbolic words. The code describes menu uploads and their shared RAM stubs, the NMI job priority, pitching and batting, linescore and substitutions, runner and fielder paths, scrolling, metatile lookup and audio. The descending decimal seed copy and calculated break-rating row address resolve two previously unclear tables.

Review links and unit lengths were checked against the edited game.asm. Fresh commentary verification matched SHA-256 d97672de71c90db952c76105802393bce3536710afe00c40ed8f99838a19da4f. The reading copy was refreshed. See verification.json and uncertainties.md.

## Final editorial acceptance

The redirect confirmed the menu entry points and hidden preset choices. Split the storage and text groups into review units, corrected RAM $0356 and the two distinct $0370 aliases, clarified the transfer boundaries and checked all review links. The final inventory has 441 units in the unchanged 158-entry scaffold. The configured commentary audit passed with a byte-identical rebuild and refreshed reading-after.asm. See [editorial review](editorial-audit.md) and [audit result](audit.json). The 900-byte representation gap remains.
