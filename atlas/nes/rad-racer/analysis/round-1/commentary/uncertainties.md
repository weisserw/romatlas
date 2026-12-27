# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 redirect questions

* INTRO1, file $07811. ReturnFromIntroStub ends before a lone zero. PrepareIntroScreen can consume A=0 directly. This contract also fits a former immediate operand, but no original opcode is known. Compare the register state supplied by reset with the title and car loaders, and test whether the IRQ loop could support a BRK entry.
* RET1, file $1C250 and $1C30A. Each $60 follows an existing return. Neither has a direct incoming branch in the current source. Compare against the neighboring guarded returns and test branch reach and fallthrough independently for each candidate. A spare return and non-code spacing remain alternatives.

### Evidence from the completed listing

[EnterTitle](source/game.asm#L6996) selects 1 and [SelectPrgPair](source/game.asm#L6453) shifts A right four times, leaving zero. [ReturnFromIntroStub](source/game.asm#L487) immediately returns. Thus the mask would already be suitable for the adjacent loader. This does not establish a lost LDA instruction. A BRK at the zero would push an interrupt frame and enter [WaitForNmi](source/game.asm#L7055), a self-loop. At the reset call, NMI is disabled and the mode byte selects an indirect vector not yet installed by the race. No usable BRK return contract is apparent. Test whether the byte has an independently supported data role.

[SetCoursePointers](source/game.asm#L1799) has two paths through its existing return, then the isolated byte before [PrepareRaster](source/game.asm#L1837). Both directions in [PanBackground](source/game.asm#L1906) also have their own returns. [ExpandRoadBend](source/game.asm#L1950) has a direct entry after the second gap. Neither spare byte has an obvious fallthrough path. Compare the local duplicate returns which do have specific branch targets, including HoldPanFraction and SkipHeightUpdate.

### Meaning still uncertain

* The pre-intro zeros and isolated pair, some trailing course tuples, the extra title-bank groups, and the trailer have no established detailed use. The corresponding regions retain local boundary notes. The two menu option bytes are equal here, so the purpose of the alternate B plus Start route remains unclear.
* The title writes the address normally associated with disk control. Its effect on this cartridge is unclear. Some music commands advance without an apparent operation. Script, sound and sprite formats describe the consumers in this build.
* [RunRaster](source/game.asm#L6101) and [BuildRasterRows](source/game.asm#L6292) describe the unmodified template at the copied addresses. The delay paths and operand updates follow from code and the pass 001 RAM comparison. No precise scanline or hardware timing claim is intended.
