# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

The working names describe the current English Rygar image. Tone and Last are inferred from the status display, defaults and local comparisons documented in [gameplay](../analysis/gameplay.md). Item bits and actor variants are named by use. In particular the two chain encounters differ in allocation and arena bounds. Only the type 31 path was tied to an ending shortcut, so the listing avoids assigning character names to sprites.

* The frozen SpriteFrameData evidence mentions $81C9. The actual operand at logical bank 3 $806F is $8139. The separate actor directory is $8674. See [DrawActorParts](source/game.asm#L394) and [SpriteFrameData](source/game.asm#L480). The room-axis names in the frozen map are also reversed in use. [LoadRoomPosition](source/game.asm#L7261) loads $8716 into the X=1 column first and $86CA into the X=0 row second. These are commentary corrections, with no boundary change.
* [Alternate cache builder](source/game.asm#L8135) and [signed scaling entry](source/game.asm#L11783) have valid machinery but no identified direct call to those entry points. The branch pairs surrounding QuarterSteps exclude fallthrough and no direct reader is known. The unused interval in the third pattern bank resembles the surrounding tiles. The coverage check and physical evidence are in [investigation](../analysis/investigation.md). No extra code or transfers inferred.
* The high-bit video command with nonzero low bits reaches [WriteSpacedByte](source/game.asm#L7725). Its shifted counter permits one write followed by two cursor increments. No claim that normal play emits it. Directory payloads are described by access pattern and boundaries. A record name does not imply every index was observed. Header, art, tables and fill remain local binary slices.
* Fixed actor handlers require the bank-five window for tail calls. The fixed region review records use an unspecified low pair because it varies by caller. [DispatchObjectType](source/game.asm#L12588) states the more specific contract. A bank number in source denotes a 16 KiB selector unless explicitly labeled as physical. IRQ shares the NMI vector but an independent IRQ schedule has not been established.

No new structural lead. Reachability of alternate entries and natural gameplay uses remain open. Further gameplay checks could compare the regular and shortcut encounter paths if a normal route becomes available. The artificial ending remains evidence of the state transition only.
