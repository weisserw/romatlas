# Round 1 editorial review

The input was pass-001 and its [redirect review](../analysis/redirect/r1/review.md). The complete [inventory](review.json) covers all 749 physical spans. The 895 unit fragments describe 348 named routines, blocks and structures. Source links remain relative to the source directory in the inventory. The [previous listing](pass-001-source.asm.txt) and [inventory](pass-001-review.json) preserve the earlier review. The new listing retains line numbers.

## Checks and repairs

- Compared the full symbol inventory with uses in control transfers. Replaced opaque direction tests, frame waits, mapper restores and repeated dispatch names. Named the two paths into the banked stage advance separately. Corrected the CPU addresses of unit fragments within execution views.
- Checked menu and stage data, score entry, gameplay initialization and video service against consumers. The name buffer overlays contact flags. Current energy and displayed energy move independently. The four scene tags share the stage byte and the demo directory has four entries despite a normal rotation through three.
- Checked the audio driver, encounter tables, sprite strip, fixed-bank motion decoder, collision and IRQ/NMI code. Added the contact recoil path and explained the four signed shifts used during the transition. Kept timed padding in place. The CHR layout is described at its first group.
- Compared both unclassified boundaries with the final directory and transfer checks. Updated comments on the mode-one life reset, sample selector, effect queue, programmed endpoints, and odd-phase heights. [Residual uncertainties](uncertainties.md) include purposes and identities that deserve no stronger claims.

All classified source is reviewed. This editorial decision concerns the current listing and leaves the two unknown bytes untouched. The [audit result](audit.json) records the independent inventory check, rebuild and reading copy refresh.
