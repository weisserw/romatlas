# Round one observations

## Redirect

At file $10382, between MakeHitBoxes and FinishHitBoxes, bank view [8,9,14,15], the width byte at index one of the first four byte rectangle is compared with $FF. BNE skips a single $00. The second rectangle is read immediately afterwards. A BRK would stack CPU $8374 inside the next instruction. Compare the selected widths from FrameRectangles and the paired pointer path with the interrupt return in Irq. Distinguish a nonreturning trap from a vacancy on an excluded width. No independent fetch witness. The map is unchanged.

## Scope

Earlier references, boundary checks, traces and tile inspection are documented in ../analysis/investigation.md and ../analysis/pass1/. Text and effect roles are based on readers and state transitions. Ratings describe uses in calculations and may differ from displayed terminology. Hit masks and range classes vary with pose. Enemy and message names describe the handlers, without asserting every combination can occur.

The screen and collision banks reuse scratch, attribute and player fields. Aliases describe the local use. RAM pointers, including ApuStore, stay RAM even if their initial bytes came from an immediate constant. The driver writes an absolute store and RTS into RAM and selects the register by changing the low operand. SaveShopFields doubles an index that already advances twice. RestoreShopFields uses it directly. The different traversals are retained.

CHR groups are physical and can supply multiple pattern windows. Individual tile meanings and the purpose of isolated zero runs are unresolved. Packed resources have identified anchors but may also contain unused entries or unrelated material. No precise internal boundaries beyond the visible indexed structures are implied.

The unresolved byte remains a local binary reference in [source](source/game.asm#L9731) between the two named parts of the rectangle builder. EndingMessages at line 20796 has four bytes although ShowEnding fetches indices zero through four. Index four reads the first opcode of FadeEndingPage. The indexed access and instruction are compatible uses of the same physical byte. Several table references use an operand below the actual first record because their indices start above zero. Examples include the support lift, spawn doors and bounce sounds.
