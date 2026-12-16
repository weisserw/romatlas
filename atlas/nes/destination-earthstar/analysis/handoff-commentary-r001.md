# Round 1 commentary handoff

Status: full CURRENT classified-source readability complete; no pending readability range. Structural map/whole-ROM task remains incomplete at 88.10% (57,751 classified / 65,552; 7,801 unknown).

Checkpoint: commentary/source/game.asm, commentary/review.json, commentary/verification.json, commentary/reading-after.asm. Frozen comparison: commentary/before, baseline.json, phase1-state.json. Source SHA256 13661473d770d796cba68aa1382560a90c6c99b620d47a49e8749dea40139f88. Fresh byte-identical verification passed; reading copy refreshed. ROM SHA256 unchanged 4728808a5afc3bff8b4bbef8db946e04e95cdf89b225a2fe1e2a9006a9152f10. Current map and internal state match frozen baseline (analysis/commentary-r001/checkpoint.json).

Scope: all 301 inventory records reviewed, 224 functional units; 20,640 Code bytes explained/named, 37,111 Data bytes explained, all unknown gaps given honest boundary notes. 1,358 routine/branch/data labels plus consistent hardware, sound, decimal, pointer and mode-dependent object symbols. Review source links refreshed. Full backlog caught up, not a repair slice.

Mechanics explained near source: PPU packet queue; NMI/video commit; metasprite allocation/OAM clipping; software packed-decimal arithmetic; cockpit projection/ratio division and object targeting; sound durations/music events/envelopes/channel ownership; cavern spawn/movement/fire/collision; terrain streams/packed masks; score; main-state dispatch; CHR-to-RAM upload.

Unresolved/deferred: exact sound identities/table extents and handler selector domains; enemy handler domains; some reused RAM meanings, art/weapon/story names; final victory/ending contract. Existing R001-SOUND-DISPATCH / R001-RESIDUAL-STRUCTURE / R001-ENDING remain actionable. Commentary/redirect-questions.md supplies bounded consumer entry points. No new reachability or ending claim. Proven CHR payload remains readable as documented Data/source contract because uploaded instruction views are unsupported (NES-002); no unsupported listing claimed.

Final editorial/archive audit reserved and pending; no audit run. No ROM/map/state/toolkit change, no runtime scenario, archive, publishing or deletion. No new toolkit issue found; existing NES-001/NES-002 preserved. Local files/evidence retained; ~941 MiB disk free after edits.
