# Round 1 — current-source readability complete

Reviewed all 99399 classified bytes: 20275 Code, 56708 Data and 22416 Image bytes. All31689 unknown bytes have honest local boundary/uncertainty notes without changed classification. Every789 scaffold entry and35 meaningful units carries reviewed credit, useful summaries and refreshed source references. remaining-ranges.json is empty. No current-source readability ranges remain deferred.

Source now explains the complete classified switch-bank/fixed-bank inventory, including startup/NMI/video/controller/audio helpers, bank/inline call contracts, room records/persistent masks, objects/spawns/typed AI, health/death and collision geometry, terrain probes, player poses/OAM, HUD, projectiles, interlude and door transitions. Contextual routine/branch/RAM/object-field symbols are used consistently. Final consistency review corrected the PPU queue contract: camera transitions discard writes with carry clear; a full queue advances the tick and returns carry set.

Fresh commentary.py verify reports byte_identical=true. Source game.asm SHA-256: 760168b0c67193d6e590f2596880943a6750c694143e3d4084477dfa393c5b32. reading-after.asm refreshed after the verified source batch. Both baseline/current map and internal state hash identically; input ROM unchanged. Evidence/checks: ../analysis/commentary-round01-completeness.json.

Unknown table/schema meanings and natural ending reachability remain explicit; see uncertainties.md and existing analysis/leads.json. R01-L07 now includes the F528 removal selector's independently masked0..7 inline-table domain and the E1E0 area-hit dispatcher. No unknown bytes were promoted in commentary. Final editorial audit remains pending for later acceptance; this phase completion does not establish whole-ROM classification or game compatibility. No toolkit issues found.

## Retained working history

# Round 1 commentary — active

Baseline: frozen round01-final, 99399 classified bytes / 31689 unknown. Classifications remain unchanged. Full readability is incomplete; no commentary handoff exists.

Completed non-code readability: all 79124 classified data/image bytes have local format/boundary/uncertainty explanations, preserving generic claims where detailed structure is unresolved. All 31689 unknown bytes now have explicit local uncertainty notes; this is explanatory review, not classification. Structural evidence and prior consumer reviews are retained in review.json and analysis/round01-*-review.json.

Completed code readability: 15565 / 20275 bytes. Functional routines and branch names cover physical [114704,116597) and [116773,119118), excluding the scaffold's unknown gaps. This includes NMI/video, controller/frame handshake, inline helpers/bank selection, audio descriptor setup, reset/title/main loop, player controls/room transition, camera and metatile/attribute streaming. Hardware and established RAM names are used consistently across the rest of source. Seventeen meaningful units retain summaries and physical bank context. Review credit remains pending for all other code.

Exact remaining frontier: remaining-ranges.json lists all pending code regions, 4710 bytes total. All switch-bank classified code is now reviewed. Continue fixed-bank physical125481 (CPU $EA19: object frame selection/rendering), through physical130829; only scaffold Code intervals are pending. Preserve source and reviewed credit; do not prepare/regenerate or rerun historical insertion scripts.

Latest verify after coherent symbols/data batch: byte_identical=true; ROM SHA-256 460ef8ae5446809fceaf90304b0949530c111d16ece24f301b8bc877babac6df. reading-after.asm refreshed. review.json source locations can shift during later edits and must be refreshed before handoff.

Do not rerun initial edit scripts: they insert preambles/comments and are historical work records, not idempotent transforms. Continue the independently maintained source/game.asm. Final editorial audit remains pending.

Audio milestone: reviewed all 1091 classified code bytes in physical [71065,72510), effective banks [8,9,14,15]. Named primary/secondary tempo engines, opcode/subopcode dispatch, duration/volume/octave/modulation commands, counted loops/return stacks and note-period/APU output. Table and command gaps remain unknown and are documented locally. Pending code is now 15109 bytes; fixed D13E frontier remains, alongside non-audio bank4 and banks5/6 code. Fresh verification remains byte-identical.

Bank4 milestone: all 1947 classified bank4 code bytes are reviewed, including area dispatch, type-$21/$28 object controllers, arena camera transitions, player start records and run-length nametable upload, alongside the audio interpreter. This brings code readability to 6022/20275; remaining14253 bytes. Source symbols retain physical bank context; exact target meanings are left mechanical where visual semantics are unresolved.

Continuation checkpoint: do not prepare or regenerate. Begin pending switch-bank records at physical81961 (bank5 CPU $8019), then bank6 physical98369 onward; fixed-bank pending begins119118 (CPU $D13E). Bank5 compact source inspection already performed but **no review credit or edits have been applied there**; reread source/evidence as needed. Every exact pending region is remaining-ranges.json; no commentary-round01-handoff.md exists because phase readability is incomplete. Preserve completed work and continue this same phase across turn/context rollover.

Bank5 resume milestone: all1269 classified bank5 code bytes reviewed, total7291/20275 code reviewed and12984 pending. Source now explains intro skip/cursor fragments, title choices, password state packing/checksum/XOR/rotation/five-bit symbols and display setup. Fresh byte-identical verify passed before review credit. Exact bank5 ranges are no longer pending; bank6 physical98369 is active. Earlier continuation checkpoints above are retained historical records.

Bank6 milestone: all2474 classified room-system code bytes reviewed. Source explains three-byte wall records, four-byte sprite/interaction records, persistent state masks, tile/attribute uploads, room changes/exits, cursor/menu/facing controls and OAM/frame services. Added consistent room-local pointer/field symbols and common object/audio aliases. Total9765/20275 code reviewed,10510 pending; fresh byte-identical verification passed and reading copy refreshed. Current continuation is fixed-bank119118(D13E); earlier bank5/bank6 frontiers above are historical.

Object-system milestone: reviewed another2897 code bytes in physical[119118,122052), excluding unchanged data/unknown scaffold intervals. Named/explained five-byte spawn descriptors, slot links/view bounds, type-specific motion/timers, patrols, bursts/children and the signed24-bit orbit integrator. Added sixteen-byte object field constants to direct indirect-field accesses where the object pointer establishes their meaning. Total12662/20275 code reviewed;7613 pending. Fresh verify byte-identical=true and reading copy refreshed. Current frontier122052/DCB4; all earlier frontiers are historical.

Collision/terrain milestone: reviewed another2903 code bytes across physical[122052,123381) and[123801,125481), excluding unchanged gaps. Source explains gravity/bounce, health/death/knockback, projectile/melee/contact rectangle construction and strict overlap, terrain axis ordering/tile probes, one-way support, altered-motion medium, signed object integration and extended-view culling. Added damage/rectangle and terrain workspace symbols. Total15565/20275 code reviewed,4710 pending; fresh verify byte-identical and reading copy refreshed. Current frontier125481/EA19 through130829; remaining-ranges.json is authoritative.
