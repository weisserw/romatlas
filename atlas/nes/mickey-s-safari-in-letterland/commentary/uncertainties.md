# Final interpretation limits

[Redirect review](../analysis/redirect/r1/review.md) and [source](source/game.asm) use physical offsets including the header. Pass-002 records the three bytes below as [Manual Data](../analysis/manual-fallback.md) at zero confidence. Their roles remain unresolved. The user authorized the classification exception. No new evidence distinguishes code from spacing.

- 1C399, UnresolvedPaletteBoundary. Thirty-five palette selectors agree with the frame, animation, box, bank and script directories. A 36th entry would read $EA as a free cache marker and take foreground colors from setup code. An independent spacer and a NOP before stage setup remain plausible.
- 1E093, UnresolvedVectorBoundary. All installed vectors, including split low and high writes, bypass this byte. A raw interrupt could use RTI but the saved frame path would have the wrong stack. A separate stub and filler remain possible.
- 1F13F, UnresolvedCollisionBoundary. The previous handler jumps away and the four response tables share IgnoreTile for empty responses. No alternate entry distinguishes a spare RTS from alignment.

[Script traversal](../analysis/redirect/r1/scripts.txt) follows 26 roots, with 375 candidate command boundaries and 17 distinct native callbacks. The revised [script source](source/stage-resources.asm) leaves 17 untraced bytes in short gaps as literal data. Callback operands support static contracts. They do not establish every branch's runtime selection.

Generic PRG blocks were compared with repeated tile runs, nearby pointer arrays and consumers including QueueLandPicture, LoadWordPicture, DecodeDirect, ReadCollisionCell and the audio parser. Exact stream partitions for banks six through twelve and some pose and sound records remain uncertain. CHR supplies planar graphics and packed resources via buffered PPU reads.

[Gameplay evidence](../analysis/gameplay.md) combines visits and edited land settings across six lands. Direct state dispatch tested practice selection, a partial ANT reward and credit page changes. Editing the credit counter skipped pages two through seven, reaching THE END and then the title. The museum and animated alphabet followed edited progression. No continuous playthrough or audio verification is established.
