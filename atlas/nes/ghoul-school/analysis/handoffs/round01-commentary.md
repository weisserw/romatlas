# Round01 commentary handoff

Status: full CURRENT classified-source readability complete; ROM structurally incomplete. Next phase redirect. No structural edits, final audit, archive, deletion or publication.

Input remains maps/pass-001.json / generated/pass-001 (180561 / 262160 classified, 68.87%; 81599 unknown). maps/current.json and analysis/state.json unchanged. Frozen commentary/before, baseline.json and phase1-state.json preserved.

Covered: all 6169 instruction regions / 13450 code bytes, all 57 data regions / 36039 data bytes, 131072 CHR bytes and 150 unknown gap notes. review.json preserves every one of 6377 scaffold records and links them to source. 311 meaningful named routine/block units cover sprite/OAM, actors/physics/contact, room/scene/layout/streaming, NMI/PPU/HUD, music/SFX, scripts, inventory and artificial celebration. No pending current-source readability ranges. Final editorial audit remains pending as required.

Source: commentary/source/game.asm; refreshed commentary/reading-after.asm. Branch/call operands resolve through frozen physical execution contexts; shared hardware/RAM/actor fields and consumer-role tables are symbolic. Width qualifiers and exact values retained. Contiguous instruction scaffolding was consolidated without changing bytes.

Examples:
- InitSpriteSet: commentary/source/game.asm:339; physical $008883, 31 accepted bytes in its unit.
- DrawActorSprite: commentary/source/game.asm:739; physical $008B94, 92 accepted bytes in its unit.
- AdvanceActorCommandStream: commentary/source/game.asm:2082; physical $00CE89, 63 accepted bytes in its unit.
- IntegrateActorMotion: commentary/source/game.asm:2869; physical $00E412, 60 accepted bytes in its unit.
- NmiHandler: commentary/source/game.asm:5206; physical $01C2C9, 37 accepted bytes in its unit.
- BuildRoomLayoutPointers: commentary/source/game.asm:7030; physical $01D468, 282 accepted bytes in its unit.
- LookupTerrainAtPoint: commentary/source/game.asm:7639; physical $01D86B, 89 accepted bytes in its unit.
- UpdateInventoryScene: commentary/source/game.asm:8462; physical $01E717, 65 accepted bytes in its unit.
- UpdateCelebrationScene: commentary/source/game.asm:8658; physical $01ECF5, 56 accepted bytes in its unit.

Important interpretations: position arrays are fraction/pixel-low/pixel-high; velocities signed 8.8. Actor behavior records store handler HIGH then LOW; equipment records use a separate command format. Stack-unwinding exits, NMI serial-write recovery, fixed raster delays and generator X-index behavior are explained rather than normalized.

Unresolved meanings and concrete redirect questions: commentary/uncertainties.md. Preserve existing disassembly questions; continue layout/transition consumers, actor/scene stream contracts and repeated reset templates. Generic uniform data retains classification without invented purpose. CHR evidence has a prose arithmetic discrepancy (16384 versus correct 8192 tiles); frozen map unchanged, source states the correct count.

Fresh verification: commentary/verification.json confirms ok=true, byte_identical=true and original ROM SHA256. Source game.asm SHA256 8d670e949391d29780abad65923e532ee3f3309906d93ab96bb80c9e5b9285e4. Reading copy refreshed after final edits. analysis/commentary/round01-review-check.json records scope and unchanged-map/state checks. No final audit invoked.

Toolkit summary: existing NES-001 confirmed documentation/API controller mismatch remains nonblocking (buttons-array workaround). No new toolkit defects/missing features identified; analysis/toolkit-issues.md preserved. No toolkit/input modifications. Full current-source readability does not establish whole-ROM classification or full game/hardware compatibility.
