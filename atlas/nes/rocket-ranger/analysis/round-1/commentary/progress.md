# Round 1 commentary • pass-001

Reviewed all 925 physical entries in the current listing, including 644 code fragments and six unknown ranges. The classified portion is 262,147 of 262,160 bytes. All 11,817 instructions have been read in their local contexts. Source has 1,459 control labels, 295 routine or block explanations and 698 equates. The 1,011 review units split across provenance boundaries where needed. The full scaffold remains intact and editorial acceptance is pending.

Manual review covered the pair-six sound engine, the eight through eleven encounter pairs, fixed-bank reset, campaign, graphics, text, timing, menus, mapper and DAC paths and the pointer and asset tables. Cross-checked lower-window destinations against selector calls, including the shared CPU addresses of UpdateSound and Boxing and the alias of StartFlight in the boxing pair. Each encounter reuses high zero page, so the equates describe the active scene. Screen and palette operands use the local address appropriate to the selected pair. OAM references use a field and sprite stride.

See [assembly](source/game.asm), [equates](source/symbols.inc), [review](review.json) and [uncertainties](uncertainties.md). The first-pass local editing helpers and notes record the original reading order. They depend on the frozen boundaries and are not an update procedure. Preserve the reviewed source itself when carrying work.

The final configured verify rebuilt the annotated source byte-identically against the original SHA-256 fbcb40053bb4601b8b03e641aaff412a54d6ef0b2d3e738011e9d808a35f68c7. [Verification](verification.json) and [reading copy](reading-after.asm) refreshed. No current classified ranges deferred. No final audit run.
