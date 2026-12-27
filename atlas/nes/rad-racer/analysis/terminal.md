# Rad Racer • terminal incomplete at pass-002

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

Rounding hides two gaps in bank 14. The physical map contains 10,018 code bytes and 121,068 other classified bytes. Sampled ROM instruction bytes total 5,943 including 512 additional bytes from artificial scenarios. The RAM raster program is a 512-byte ROM upload image, with execution in RAM accounted separately. See [bank totals](progress.md), [routes](scenarios.json) and [current review](../commentary/editorial-audit.md). Courses 1, 2, 5 and 8 and the ending were visited across normal and edited scenarios. The ending used an edited shortcut count. No unassisted completion or credits claim.

## Coordinator rejection decision

Checked [round 1](redirect/r1-static/handoff.md) against its [edge and window results](redirect/r1-static/check.txt), [round 2](redirect/r2-pairs/handoff.md) against the [comparison](redirect/r2-pairs/compare.txt) and both against the [current listing](../commentary/reading-after.asm). Fixed slots 14 and 15 determine the two boundaries. Each candidate is a single $60 between an RTS and a routine with an independent entry.

* RET1a at file $1C250, CPU $C240. BEQ at $C239 and the alternate vehicle pointer store converge at $C23F. RAM $0600 calls $C241. The stereo path still needs the mapper writes. An extra early exit has no supported role in either contract.
* RET1b at file $1C30A, CPU $C2FA. The fraction hold exits at $C2C3, and the two pan updates return separately. The bend call at $C2B3 enters $C2FB and copies samples past relative branch reach before testing carry. Its own hold exit handles that condition.

The six comparable second returns at $C2C3, $C75E, $CB83, $CCF9, $CE73 and $D134 all have independent branch conditions. Three lack sampled execution, illustrating why execution is unnecessary for a static exit. The wider set of 187 mapped returns is biased toward recognized control paths. It supports the guard interpretation where conditions exist but cannot rule out a retained standalone stub here. A JSR frame would work equally at any RTS. Entry placement and repeated opcodes alone cannot separate that interpretation from a duplicated boundary byte.

The short fixed-bank data gaps elsewhere are eight-byte course tables. Course indices 0–7 and row windows yielding 0–31 or $FF do not select these bytes under the tested contracts. The adjacent entries have odd addresses, and removing either byte alone in the local page comparison changes no branch crossing. No positive spacing pattern emerges. In contrast, INTRO1 also matched five zero-mask idioms and local zero tails, with no supported trap contract. Its data evidence does not transfer to these two bytes.

Neither a forced return nor repeated course play distinguishes the alternatives. No concrete revised test or ready proposal remains. Retain both unknowns pending evidence such as a separate return contract or supported spacing convention. The blocked dispositions in [leads](leads.json) describe individual hypotheses. All phases reached handoff and no operational blocker remains.

## Verification

[Pass 002](pass-002-verification.json) and [final commentary audit](../commentary/audit.json) both matched the input byte for byte. Current store, export, frozen map and checkpoint share SHA-256 2dcff31a69606e9ad5f868ccae1d5d71e93548a2e38b1bb99d95aab4ad012226. Both validators passed. See [commentary](../commentary/progress.md) and [uncertainties](../commentary/uncertainties.md). Local toolkit report NES-01 records the missing RAM execution view and the separate listing workaround.
