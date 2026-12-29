# Round 2 commentary handoff

Current-source readability complete for [pass-002](../maps/pass-002.json). The frozen map and state match current and internal state at 6df54353ea5b1d3a812759da8530e1c47a702e5a3a01e6cfebfe1e1c910563bc. [Round 1](../analysis/round-1/commentary/progress.md) was preserved in full before preparing the new baseline. [Carry checks](../analysis/c2/carry.py) compared every physical interval, execution view, scaffold identity, input image, layout and generated source outside the two changes.

[Source](source/game.asm) covers all 980 classified regions and the one explained unknown. [Inventory](review.json) contains 981 reviewed entries with 1,378 reviewed units covering 393,232 bytes including 24,926 code bytes. [Checks](../analysis/c2/finish.py) compared unaffected unit records, rebuilt source locations and checked coverage, symbolic transfers and 30 alternate BIT entries. No readability ranges deferred.

- [Text decoder](source/game.asm#L9801) now uses two symbolic pointer columns for seven controls. The advance loop accounts for Y, carry and the preserved carry through INC. [IRQ copy](source/game.asm#L18957) explains its misaligned start and separate frame question.
- [LoadTrack](source/game.asm#L5397) uses eight symbolic columns for 36 channel starts. [Track checks](../analysis/c2/tracks.py) locate music on both sides of the effect data. The [last noise part](source/game.asm#L9203) continues in PRG 14. [Effect assignments](source/game.asm#L9183) explain the dual voice list. The noise pitch command has a bounded usage note.
- [Uncertainties](uncertainties.md) include the one unknown title byte, physical [118986,118987). No new structural leads. Whole-ROM classification remains incomplete.

[Fresh verification](verification.json) passed byte-identically with ROM SHA-256 e29f1cb84391e799275059f3620cafe4ed40768e0eedfbaca08936ce9dce3008 and source SHA-256 921e5a3ad84ecef69665adcf33e1afd807c17f6e472d3027849675bc1bfa9d0b. [Reading copy](reading-after.asm) refreshed. Editorial acceptance pending. No final audit run.

## Final editorial acceptance • pass-002

[Audit](audit.json) passed after [redirect review](../analysis/redirect/r2-title/review.md). All 981 entries and 1,379 units reviewed across 393,232 bytes. The title palette and attributes now have separate unit records. No deferred source ranges. Classification remains incomplete at [the isolated title byte](uncertainties.md).

Rechecked all physical bounds and contiguous unit spans. Digits identify tracks, sections or tile groups. No address-derived names or numeric transfers found. All 30 literal memory operands encode overlapping BIT paths. The two alternate noise loads now use symbolic pitch operands. Added nametable masks and clarified the title return, temporary pattern switch and distinction between 32 source colors and 35 RAM colors. Text controls and the repeated IRQ suffix agree with the updated boundaries.

Standalone verification and the audit rebuild both matched the original ROM byte for byte. [Verification](verification.json) records source SHA-256 1fb38993237bece61d9939c8a6cd84a7371fed7e7c7ff5cb8302703a876dcdcb. [Reading copy](reading-after.asm) refreshed with SHA-256 f6b98906e6e62ff36f8c8032c543c6b3bc86ecef94f369d5895de0dfd2c7a00c.
