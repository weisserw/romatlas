# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

### R1 mechanical readings and redirect questions

Slot type, movement and hit response are distinguishable from field usage. Exact enemy identities, item names, artwork assignments and some mode names remain tentative. The same page-one buffers serve password, display and stack transfers. Treat lookup aliases as operand descriptions and preserve the effective bank context alongside each PC. Names on unclassified screen-bank call destinations describe the caller's phase. They do not establish a complete function or a new structural label. The current physical gap list is ../analysis/r1/unknown.txt.

* Check physical [0x17206,0x17216) in PRG 11. The prefix calls SelectObjectAction and stacks the word at $9206,Y immediately before TenPointPathActionVectors (game.asm line 16785). Compare this contract against the classified object dispatchers and the first handler at $920E. A missing natural selector alone does not invalidate the contract.
* Check [0x1CC35,0x1CC38) in PRG 14 against the command words used by DispatchSoundCommand (line 20701). Its possible tail target is the phrase decoder at $CA3D. Inspect the stack and Y convention and neighboring entries before assigning it.
* Compare [0x11C77,0x11C7B) and [0x11CDF,0x11CE3) in PRG 8 against the player level tests in nearby kick selectors. Check whether a directional input or pose vector reaches each four-byte prefix.
* PRG 10 has small gaps at 0x1425B, 0x14CE6, 0x14D17 and 0x15C89 with ordered values. Look for indexing from the adjacent action phases and quest delays. Test generic non-code separately from any table-length claim.
* Retain the existing bank 12 spawn command and room record questions. The handler at ReadSpawnRecord (line 19138) treats $F0 and above as commands. Follow its biased vector words independently of the regular four-byte entries. For PRG 7–9 compare indirect destinations with both actor and screen-bank phases before assigning a PC to physical storage.
