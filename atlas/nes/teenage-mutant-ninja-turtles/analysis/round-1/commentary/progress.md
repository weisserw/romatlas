# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1, first edit batch

Verified fixed bank and graphics pass byte-identical, assembly SHA-256 92dd0c57cfe208ac71ceb5cc2c049b3d3a067ac87a8472833ebf1da68f14d6a9. Header [0,16), fixed PRG and CHR [114704,262160) annotated with object arrays, NMI queue formats, scrolling, terrain, exits and graphics structures. Switched-bank names and dependent references still pending. Continue with [16,114704) in the same phase. Local ledger analysis/c1 stores the notes and source edit utility. No redirect handoff.

## Round 1, sound and scenes

Verified banks zero and one after integrating the status bar, APU stream driver and area layout records. Verified again through bank three with assembly SHA-256 dde90548a5704e4e806d88239daa6ab4a92fab7df2f3190de65932ff1f3a6a47. Scene groups, information panel, messages, scripted input and intro now annotated. Remaining physical [65552,114704), including dependent gate names, followed by reading checks. Work continues.

## Round 1, movement

Bank four annotated including terrain responses, scrolling triggers, swimming, object record parsing and ending overlays. Verified byte-identical ce52e356b22f6c036e6b4e01ee5cd6ecd12c115fb85052c6f736f85b1eb6045e. Remaining [81936,114704), dependent names and reading copy checks. No redirect handoff.

## Round 1, completed current-source review

All 1,333 regions and 2,693 unit records cover [0,262160) with source locations checked against [game.asm](source/game.asm). This includes 22,206 instructions over 48,577 code bytes, 213,580 classified non-code bytes, and explanatory notes on the three unclassified single bytes. Header, all eight 16 KiB PRG units and 32 CHR pages are covered. Fixed callers distinguish the requested bank from the actual lower mapping. The frozen map and original source remain unchanged.

The last two banks cover actor dispatch and motion, frame streams, collision and damage, room encounters, object creation and scripted play. Reading checks led to specific aliases for action IDs, input masks, probe offsets and responses, animation directories, mapper gates, OAM fields, collision records and scratch lifetimes. They also resolved four numeric bank-sensitive transfer operands. Split selectors, roster attribute commands and screen clears now have notes at their data blocks. No classified source ranges remain deferred.

Representative [reading copy](reading-after.asm) checks, with lines two higher than the build source:

- [DecodeMusic](reading-after.asm#L2296), [SetInstrument](reading-after.asm#L3103) and [StartSound](reading-after.asm#L3683) trace descriptor priority, high-nibble command selection, packed duration and envelope parameters and channel state.
- [CheckClimbExit and ClimbDown](reading-after.asm#L10182) use named offsets, terrain classes and actions. [ProbePlayerTerrain](reading-after.asm#L10910) shows the response records, their $FF sentinel and the distinction between assigning and invoking an action.
- [ComputeDirection](reading-after.asm#L19275) saves signed-axis information and quantizes distances. [SelectSlope](reading-after.asm#L19316) unpacks the slope nibble and [BuildVelocityVector](reading-after.asm#L19350) restores signs to fixed-point components. [PackFinalConditions](reading-after.asm#L22419) supplies the condition byte used by [TestFinalConditions](reading-after.asm#L22176).
- [ScanEncounterList](reading-after.asm#L24786) follows area and room pointers, record markers, camera page constraints and the decision to defer creation while occupied.
- [BuildSpritePage](reading-after.asm#L27586) reserves front slots before scattering. [ReadSpritePart](reading-after.asm#L27795) separates signed position from style reuse and handles reflection, clipping and sprite budget.
- [DispatchInlineWord](reading-after.asm#L28965) consumes the JSR return address and restores Y. [DrawRow](reading-after.asm#L32771) maps the tile bank and emits sixteen pairs. [DrawRowBlock](reading-after.asm#L32872) and [UpdateTerrainNibble](reading-after.asm#L33024) show how block and terrain data feed the queue and packed collision page.

Fresh [verification](verification.json) byte-identical to input dc9acc00f081ffc396ec4c8477904e1a5046c242081ebadabef3503ee0d99628, source SHA-256 7d00ab64a93dabd2c1fb27ae20e0c675e74c4f3b593dc3ae6c4a5ee39da5ca20. Refreshed the reading copy and checked it against all build-source lines. [Uncertainties](uncertainties.md) lists the remaining semantic limits and redirect questions. No new toolkit findings. The prior [controller issue](../analysis/toolkit-issues.md) is unchanged. Editorial audit remains pending for final acceptance. The classification gaps remain open.
