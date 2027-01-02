# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

The review keeps the physical gaps from pass-001. All intervals below are half-open. Fixed-bank code uses PRG slots 14 and 15. Its two lower slots vary. Reading-copy locations refer to the round 1 revision.

* [0x1D9E1,0x1D9E3) follows the direction jump and precedes the action return at line 11108. At line 11068 the action test splits at sixteen, then the index is doubled. All sixteen words at line 11140 target named motion handlers. No index in that domain consumes the pair. Compare other input tests and look for reads in the fixed window, including indexed accesses. The dispatch table alone cannot explain these bytes.
* [0x1F889,0x1F88A) at line 13476 follows an unconditional effect return. The note decoder and song entry contracts skip the extra byte. Test for computed calls or a separate immediate-return stub by enumerating sound control transfers and checking return conventions. No separate execution demonstrated.
* [0x20009,0x2000A) at line 14646 is between an unconditional return and three fixed vectors. IRQ points directly to the RTI shared with NMI. Examine whether the exact vector boundary and lack of code entry support generic non-code independently of a claim about padding intent.

Two previously isolated callbacks have static installation evidence. At physical 0x1D4E3 and 0x1D92B the actor token $6E takes priority $FF and two little-endian words. InstallActorTrigger and StoreTrigger place the first word in the predicate fields. TestActorTrigger invokes that word through InvokeCallback. These records name MoveWithHospitalScroll ($D4F1) and MoveRingActor ($DB30) respectively. This identifies a contract, without establishing natural selection. See source lines 4610, 4686, 10509 and 11060.

Remaining interpretation limits include the subdivisions of bank-zero graphics and palettes, named scene descriptors, the voice tail outside counted samples, and the use of some isolated audio helpers. Actor scripts name handlers in storage order. Branches and repeat commands can skip, revisit or share records. RAM aliases describe the owner during the indicated scene only. The same selector number can have different significance in MMC1 and physical bank contexts.
