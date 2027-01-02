# Round 1 commentary handoff

C1 is complete on the verified pass-001 map. [Manifest](manifest.json) and [frozen state](phase1-state.json) match the workspace map and state SHA-256 98a349adc87712fe568efbff8ca5482d5c904e669b275c08b2d21c46623609d8. No classification changes. [Buildable source](source/game.asm), [reading copy](reading-after.asm), [review](review.json), [verification](verification.json), [redirect questions](uncertainties.md).

Reviewed all 719 scaffold entries, including 717 classified regions and two explained unknowns. The 1,247 unit records partition their parent intervals, including continuations across evidence boundaries. All 12,165 instructions are present. Shared RAM, actor fields, mapper registers, data views, direct transfers, callback words, pose and effect references have symbolic names. Physical offsets and CPU views remain in the review and map. Distinct pairs that use the same CPU locations are separate. The two generic jumps to the window base retain an unresolved target.

## Checks in reading-after.asm

* Lines 1815–2149 and 3437–3545 connect rival contact, the projection against course knots, the weighted heading and the two pointer bundles. Reviewed the comparison carry used to select the larger clearance and the bias of each signed product.
* Lines 9127–9573 connect the destination and orientation to the relative strip pointer, attribute phase, prefix and suffix extraction, dictionary lookup, escape runs and published video queue. The NMI consumer starts at 8058.
* Lines 12117–12511 cover track wait, command dispatch, packed time, command widths and the saved-stack fault path. Audio streams and patch conventions appear near 4973.
* Lines 14141–14421 explain position locking, coordinate-dependent length, the prior-sample filter and the stack contract for a banked event. The descriptor reader at 14950 explains its source words. Verified that the NMI override lookup starts at index two above the event pointer.
* Lines 5563–5798 distinguish a closing press from the active lateral barrier and follow the two-slot mask through loss and victory. The source gives the precise inclusive bounds and special simultaneous case.

Reviewed the expanded listing for long gaps and repaired misplaced explanations, transfer names, index biases and the two-byte boss offset note. The final verify and read commands passed. Source SHA-256 9299f974fdcfb456f36270a164269fcdfc2eea8899de322bf6cb68593a62123e. Rebuilt ROM SHA-256 acaf5fac5e6859b23b424e97b994723e923d314d6a0efb6912e14f5747f1039f. No pending classified readability ranges. Final editorial acceptance remains pending.

Redirect should evaluate R1-A and R1-B independently. CourseGeometry, the same-CPU placement read and PossibleScorePairs are additional data interpretation findings with exact ranges and bounded checks in [uncertainties](uncertainties.md). Large resource interiors remain partly understood. No new gameplay claims, live reachability guarantees or map edits in this phase. Local C1 working notes in ../analysis/c1 are keyed to this baseline only.
