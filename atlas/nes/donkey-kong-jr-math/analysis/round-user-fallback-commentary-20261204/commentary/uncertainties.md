# Current-source meanings and redirect questions

All classified source has been read and explained mechanically. These are localized semantic/entry uncertainties, not unread work or pending naming batches.

- Indirect dispatch at CPU $F135–$F179 (physical $3145–$3189) indexes words relative to CPU $BFFE using twice the command high nibble. The base mirrors the IRQ vector at physical $400E, but nonzero indices advance into $C000 PRG tables. Derive the finite command domain from EnqueueDeferredDisplayCommand callers and inspect selected handler entry/stack contracts for R1-L01/02. Handler inputs are scratch zero payload and scratch one low-nibble parameter; synthetic return is to CPU $F135. The two-byte ring wraps at $2E bytes and rejects occupied slots. Natural selection is not required for a supported static routine role.
- Only physical [$0696,$0699) remains unknown: an isolated DEC countdown/RTS interpretation competes with opaque bytes. Other former gaps are now static code with local source contracts.
- QueueSingleTileWithAvailableCapacity at $F4A3 supports cursor 0..58 normal serialization. The actual caller/capacity guarantee is unknown; F305 restores Y and X while F4A3 saves X only. Do not infer a safe overflow return.
- Exercise initialization is concrete at BeginNextExerciseProblem ($E7FC): phase five increments problem count, clears arithmetic arrays, generates operands, computes the answer and resets displays, then phase one constructs expected-answer digits. Distinguish frame-enable $041F, mode $4A, type $EA, phase $EC and count $0402. Follow menu/selection writers and this graph for a supported shortcut; count changes alone do not initialize a problem. SelectExerciseTypeFromPlayer ($E32D) maps a sprite pose/component Y to type and restores that type's score.
- Exercise B action ($E674) edge-detects B during active digit interaction, rebuilds operand/answer displays, sets phase $16 and restores the player/source pose. Its identity as the externally described question-mark give-up action remains tentative.
- Completion/replay flags describe mechanical branches, not a complete asserted gameplay narrative. Some visible result distinctions remain uncertain.
- Mixed tables/display records retain unresolved original subobject boundaries and tile meanings. Named CPU equates identify established consumer views; they do not claim original linker layout. Prior bounded inspection supports generic data without requiring complete semantics.
- Audio effects are named by channel/request bit. Pitch, duration, envelope and priority mechanics are explained; visible event associations and original tune names remain unresolved.
- IRQ vector $FFF0 points into accepted audio data; no IRQ routine contract is implied.

No new toolkit issues during commentary. Existing confirmed NES-001 remains in analysis/toolkit-issues.md, with workaround and no blocker.
