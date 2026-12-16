# Round03-a02 correction

Coordinator found incomplete a01 region-start inventory: E443 indirect trampoline lies inside a multi-instruction Code region. Preserve completed a01 unchanged. Walk every accepted Code view to exact instruction boundaries with configured release decoder, inventory all indirect/JSR-next/stack instructions, and investigate actual bounded scene-script opcode10 routine pointers and target effective contexts. No map/source/ROM changes; no runtime execution. Current frontier: full instruction inventory and script consumer/producer closure.

Completed: full instruction inventory and omitted-stack inspection; actual scene script producer domain empty for opcode10; no newly supported target/context. No ready lead or interrupted frontier. Updated rejection review findings.md awaits coordinator.
