# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 — current-source review complete

Input pass-001. The frozen map, state and [original reading copy](reading-before.asm) are retained. Reviewed all 182 physical regions and 437 units, including 325 code units and 112 data, text, pattern or padding units. The units cover the 262,160-byte image without gaps. All 9,565 instructions in 20,002 code bytes have symbolic memory and control-flow operands. Both task windows at $A000 retain distinct labels, and shared scratch storage has local aliases for IRQ calculations, time, menu and race state. Region and unit locations were checked against [game.asm](source/game.asm). No ranges deferred.

The source explains race physics, driving policy, qualifying and championship progression, password fields, message controls, sprite projection, IRQ strips, NMI queues, mapper selection and sound events. For concrete open questions see [uncertainties](uncertainties.md). Material assumptions include service and wear, alternate entry selection and visibility of the raster effects. Reviewed storage boundaries remain independent of these interpretations.

Fresh [verification](verification.json) passed byte-identical with SHA-256 618cc3e839e0747eabc863c41326b309324cfd5d23654f7bfb204264b686f59c. Refreshed [reading copy](reading-after.asm). The [inventory](review.json) retains pending final editorial acceptance. No classification edits or lead IDs were needed.

## Round 1 — final editorial acceptance

Unchanged pass-001 and redirect-001. [Final review](editorial-audit.md) corrected two physical bank aliases in UpdateMarkerObject, expanded the PRG 12 records and integrated measured coverage of advice, pit entry, interrupts and passwords. The [audit](audit.json) passed 182 regions and 442 units with a fresh byte-identical build and refreshed [reading copy](reading-after.asm). All 1,773 direct branch, jump and call operands resolved to the expected physical destinations. No deferred ranges or pending editorial work. [Interpretation limits](uncertainties.md) distinguish static contracts and artificial tests from natural play.
