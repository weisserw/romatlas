# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 — current source reviewed

Input [pass-001](../maps/pass-001.json), frozen map and state digest 47082862235355762c7a77696aed686ae5e39704efe97dad86ee9d2b91e668e1. The independent [assembly](source/game.asm) covers all 141 scaffold intervals, 729 reviewed units, 14,165 instructions and the five unresolved intervals. The 642 code units include public and indirect entries, shared continuations and meaningful internal blocks. See [review inventory](review.json). No current-source ranges are deferred. Final editorial acceptance remains pending.

Named the eleven-slot animation and motion arrays, queue formats, controller transitions, scene loads, camera clipping and tile expansion, platform tests, door and quiz progression, password checks, audio interpreter, mapper and interrupt hooks. All branch, call and direct memory operands have symbols. The actor, scene, interrupt and script tables now link to handler labels. Uncertain resource boundaries and the special reset alias are explained in place.

The [final verification](verification.json) matched all 262,160 bytes against ROM digest 593d549b75636a7bd549627f1539329c7e37fc4a4ea464eff6575f663092acbf. Assembly SHA-256 5e3750b1252b43e6365c56a5dbef67856f0c7025a3a9c17d082398373a9c1988. [Reading copy](reading-after.asm) refreshed. Keep the edited source and review file as authoritative. The round-specific annotation helpers in analysis/c1 assume the original pass-001 boundaries and must not be applied to later work.
