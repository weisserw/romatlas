# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

### Round 1 fixed-bank batch

Fixed services and interrupt / main flow, shared RAM, mapper recovery copies, directory and data annotations applied. First edited rebuild passed byte-identical (source 4b4fd6df0ba548db9d72e069d2d2497ae2865fc8ead7577c87247dd459df522e). Remaining code bodies are the pending entries on pages 0, 2, 3, 4, 5 and 14. Further operand, prose and data review follows. Local working annotations live in analysis/c1 with the source edit and inventory script write.py.

### Field, scene, object batch

Physical page pairs 0/1, 4/5 and 6/7 now have stage annotations and object fields. Rebuild 93c1b7bdec1d650ff043029d49636ab80ec87ee9a7a2015cb8fe3b5a0f78c0bf passed byte comparison. Page pairs 8/9, 10/11 and 28/29 have pending code. Further shared operand and format review pending.

### Action and audio batch

Reviewed script and sound pages. Verification passed byte-identical, source d7d4785e71a645524153e214bfd1853fec5e443ff889925d287958c96e054978. Page four code plus final operand and reading checks remain.

### Round 1 current-source handoff

Complete across pass-001. The earlier batch notes describe intermediate states. [Inventory](review.json) covers all 693 entries with 1,048 reviewed units. Rechecked unit spans, source locations and definitions. All 11,362 instructions have named control and memory references where applicable. Shared storage aliases distinguish unrelated uses in the menus, falling tiles, audio, actor and script paths. Data includes high-window recovery contracts, page and slot records, packet and raw pattern formats, interpreter tables, text controls and scene descriptors. [Uncertainties](uncertainties.md) covers both explained unknowns and limits on semantic inference. No classified-source backlog remains. Editorial acceptance stays pending.

The [reading copy](reading-after.asm) was refreshed after the final [verified build](verification.json). The current map, internal state and both frozen comparison files have identical SHA-256 d019f3c26b5e40b77d1d1ed66447ad2c38f51988d2fc4590f6fd4fa0b59f0bac. The source hash is a8fb47e95b4e4cb21a2bfe1c73942b1ab8d001d9f991c9645f15c3f287bc4c7b. The rebuilt ROM is byte-identical to the unchanged local input, SHA-256 ca5e923560757524879f28a3ed8ec3ecfeeebab3c981deb487fc3ec2ff59cbaa.

Representative checks, using [source/game.asm](source/game.asm) lines. The reading copy adds two header lines.

- DrawSector 1222 and AimWalker 3855 through AdvanceWalker 3951 explain directory order, signed velocity scaling, target centers, the missing column and projection onto screen axes.
- ValidatePassword 8168, UnpackPasswordGroup 8267 and BuildPassword 8364 connect four input symbols to three bytes, the state and name checks and the reverse packing loop. The final check separated the alternating-bit mask from the keyboard count.
- DispatchVoiceCommand 9212 and ReadScriptCommand 13754 show how the two synthetic return conventions differ. NextScriptPair 13788 is the normal exit for a script handler. CallPage 16956 preserves the previous mapping independently.
- ExpandPackets 15922 distinguishes one-source-byte repeats from inline literals. DrainVideoRing 17000, CheckRemainder 17180 and AdvanceVerticalRecord 17244 explain publication, exact fit and rebuilding a partial record with a 32-byte destination stride. DecodeText 17376 and LayoutText 19316 separate pattern allocation from visible commands.

No toolkit issues found. [Toolkit report](../analysis/toolkit-issues.md). No new runtime experiments, external transfers or map edits. The working notes in analysis/c1 describe the round-one edits only. Preserve reviewed source and inventory directly when carrying work forward.


### Round 1 handoff correction

UnpackPasswordGroup concatenates a, b, c and d as six-bit values. The three output bytes are `aaaaaabb bbbbcccc ccdddddd`. The earlier explanation incorrectly spread d across all three bytes. The [shift check](../analysis/c1/check_packing.py) follows each ASL and ROL in source and passed all 24 single-bit positions, zero, all ones and a mixed input. Rechecked the inverse extraction, flag import and export, two-by-two cell masks, item colors, selector nibbles and sound presets. Clarified the field positions in source and refreshed the inventory, reading copy and verification. Editorial audit remains pending.

### Post-redirect naming repair

The fixed gateway trio now uses FirstReservedKernelGateway, MiddleReservedKernelGateway and LastReservedKernelGateway at source lines 14835, 14843 and 14851. The earlier numbers came from applying the lower-window slot calculation to fixed addresses. Checked the remaining numeric families. The two post-writer gaps now use PanelsWriterGap and KernelWriterGap. The actual ASCII revision field alone is KernelRevision. All 1,048 unit locations match and line numbers stayed fixed. The [fresh build](verification.json) is byte-identical and the [reading copy](reading-after.asm) is refreshed. The latest source SHA-256 is d55c5362de29404864394ae30bf7f5f7806fcbf7f0fe9bb63f5e2333ed02723b. The frozen baseline and map are unchanged. Editorial audit remains pending with the coordinator.

### Final acceptance

The initial audit rejected review paths prefixed with source/ because it resolves paths from inside that directory. Corrected all 1,741 paths to game.asm with unchanged line numbers. [Audit](audit.json) passed on d55c5362 with 693 reviewed entries, 1,048 units, a fresh byte-identical build and refreshed reading copy. See [editorial findings](editorial-audit.md). This supersedes pending notes above.
