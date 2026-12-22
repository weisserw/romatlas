# Legendary Wings — NES handoff

## Pass-003 final handoff

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Of these, 131,087 have structural support (124,635 Static and 6,452 Observed). The user explicitly waived structural proof only for the exact remaining physical range [[99023,1]]. Region 787 at file $182CF, PRG bank 12, CPU $82BF in [12,13,14,15] is generic Manual Data with unknown meaning. Both the polling jump and Start branch skip $60. A literal and a vestigial RTS remain possible. The confidence field reflects the exact authorized annotation, with no claim of execution or proof of a data role. The [rejection review](redirect/r2-choice/review.md) still applies.

The [map](../maps/current.json) covers 26,057 code bytes and 105,031 other bytes including the header and exception. The [checkpoint](pass-003-verification.json) and [commented assembly](../commentary/source/game.asm) rebuilt byte-identically. Store and map validation passed. The [strict audit](../commentary/audit.json) accepted 786 regions and 1,120 units. No pending leads or editorial ranges remain. See [progress](progress.md) for bank counts and [remaining uncertainties](../commentary/uncertainties.md) for semantic limits.

## Historical pass-002 structural result

Pass-002 ends incomplete with 131,087 of 131,088 physical bytes classified. The 26,057 code bytes include 6,452 bytes mapped from observed execution. The other 105,030 classified bytes include the iNES header. Counts include static inferences. Neither the rebuild nor emulation establishes full hardware or gameplay compatibility.

File $182CF, physical PRG bank 12, CPU $82BF with slots [12,13,14,15], remains unknown. A backward jump skips $60, and the Start branch targets the following instruction. Review the [rejection and competing explanations](redirect/r2-choice/review.md) before reopening. A demonstrated return convention, a bounded data consumer or independent layout evidence could change the decision. Replaying the same menu cannot establish a role.

## Lead outcomes

All four [round 1 proposals](redirect/r1-dispatch/notes.md) were independently verified in round 2. No ready leads remain.

| ID | Accepted finding |
| --- | --- |
| spawn-01 | Ten bytes previously decoded by fallthrough are five stage coordinate pairs. |
| dispatch-01 | Thirty target lists contain 320 little-endian words. |
| flow-01 | Handler and helper paths add 9,536 code bytes. |
| records-01 | Tables, mixed records and trailer add 5,855 data bytes. |

Separately, scene type 2 reads fixed $DC02 as data, then reads two bytes of the next routine. A possible overread makes the intended palette length uncertain. Stage 5, boss, diversion, victory and staff visits used artificial state. See [gameplay](gameplay.md) for the corrected diversion evidence.

## Reading and resumption

Use [current commentary](../commentary/progress.md), [uncertainties](../commentary/uncertainties.md) and [phase history](progress.md). The preserved [round 1 review](round-1/commentary/progress.md) predates the spawn correction and expanded handler coverage. The workspace holds replay scripts, traces, snapshots, lead records and checkpoint reports referenced by the phase notes. These local evidence links may be unavailable in a document-only copy.
