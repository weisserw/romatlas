# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Round 1 pass-001. Traced all routines through $EC8F in the fixed CPU view and drafted names and comments in ../analysis/names1. RAM definitions, inline data, source integration, inventory and verification pending across the image. Redirect can use $E568 and $E589 key-index sequences to exercise $9F56 without RAM edits.

## Round 1 handoff

Completed the above work on pass-001. Reviewed the full current source in source/game.asm and all 646 scaffold entries, including 436 code records, 157 inline source words, 37 further data records, four images and twelve unresolved ranges. Review units for 332 named routines and structures are split across fragment boundaries. No current-source ranges deferred. The 43 structurally unknown bytes retain boundary notes and independent classification status. See uncertainties.md for redirect, especially physical $0451.

Named task frames, queue commands, stage and object fields, shared scratch roles, palette masks, sound voices, branch destinations and embedded source references. Follow MainTask and ScheduleTasks for execution, UnpackBoard and ApplyGravity for movement, ValidateEntry for resume and stage browsing, and DecodeSoundEvent for command streams. Inferred names describe static roles even for unused helpers. Baseline and subsequent builds including handoff matched the input SHA-256 98ec7f44b4ef591b90f9f8a8028210e9d083ef9095653c4ed8c22a4c2e080391. Refreshed reading-after.asm. Editorial acceptance pending. No toolkit issues found.
