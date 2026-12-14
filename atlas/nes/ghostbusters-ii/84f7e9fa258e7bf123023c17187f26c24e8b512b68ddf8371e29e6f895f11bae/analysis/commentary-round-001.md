# Commentary round 001 handoff

**Full current-source readability gate complete. ROM classification incomplete.**

Input checkpoint remains `pass-001-final`: `maps/current.json`, `maps/pass-001-final.json`, `analysis/state.json` and the frozen commentary baseline/state share SHA256 `6d60ea202081e1b95bd3af880687e3f77644af59b55309fadf86b47272b62eeb`. No structural edits.

Reviewed all **779 scaffold entries**: 598 Code / 19,915 bytes, 35 Data / 26,744 bytes, 14 Image / 144,384 bytes and 132 Unknown / 71,117 bytes. The 636 reviewed unit records include physical ranges, source locations and available execution views. All currently classified source has routine/control-flow/data prose and coherent symbols. No readability ranges remain deferred.

Maintained source: [game.asm](../commentary/source/game.asm), [symbols.inc](../commentary/source/symbols.inc), [reading copy](../commentary/reading-after.asm). Coverage includes car mechanics in PRG0/1, river/Statue mechanics in PRG2/3, foot/museum mechanics in PRG4/5, menus/credits/presentation in PRG6/7, resource trampolines and all classified fixed-bank audio, frame loop, mapper, queue, bulk transfer, sprite expansion, HUD/text and spawn-stream code. Saved scenario identities corrected the initial scene-prefix mix-up before completion. Purpose-specific branch names include background progress selection, formation activation, reverse camera scroll and credits record parsing; uncertain fields retain mechanical names or address-based field aliases.

Data notes explain the thirteen 16-byte palette / 1024-byte nametable pairs, bank/pointer tables, packed scene descriptors, vectors, CHR bitplanes and uniform non-code runs. Unknown notes explicitly allow referenced fragments and mixed structures without inventing classification. Shared RAM contracts, scene-local reuse, MMC1 register values versus physical banks, and artificial versus natural reachability are stated in source.

Fresh [verification](commentary-round-001/final-verification.json): `ok=true`, `byte_identical=true`. Source SHA256: `game.asm` **2113697b9b24668890adf024ec873be1b75935650821867c43d4798d4ce50221**; `symbols.inc` **3ddec4478b798655eebd4dd2ce5aa19e6aa92d5029192f4944f0e01a46e7bd3e**. Reading copy refreshed after the final source edit. [Scope check](commentary-round-001/scope.json), [read-only checker](commentary-round-001/check-scope.py), [remaining list](commentary-round-001/remaining.json).

Unresolved meanings and structural research: [uncertainties](../commentary/uncertainties.md), existing [redirect leads](leads.json). Principal questions remain indirect collision/spawn/script targets, audio/resource table extents, object-type identities and natural credits/boss routes. Those are documented uncertainty, not skipped current-source explanation. River B-button behavior is named as a secondary action; foot Start probably launches the trap based on its grounded activation and capture mechanics.

Final editorial audit is pending and was not run; reserve it for terminal acceptance. Whole-ROM classification remains **72.87% (191,043 / 262,160)**. No ROM/toolkit modifications, publication, archive, cleanup or deletion. Local source and assets must be preserved across later map changes; follow physical ranges and affected dependencies rather than rerunning the one-shot edit scripts.
