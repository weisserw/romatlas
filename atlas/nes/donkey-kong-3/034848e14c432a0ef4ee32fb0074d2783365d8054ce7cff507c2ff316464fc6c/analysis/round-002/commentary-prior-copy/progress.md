# Round 001 commentary progress

Current-source readability complete across all 69 frozen scaffold regions: 24,592 physical bytes, comprising 10,793 classified code, 5,607 data and 8,192 CHR image bytes. No interrupted/deferred readability ranges. Whole-ROM structural classification remains a separate measure and has a concrete platform-table question.

Maintained `source/game.asm` plus `source/symbols.inc`: 221 callable/shared continuation entries, 570 branch targets and 288 RAM/object aliases; refined 510 block labels to include the state or target they access. Substantive algorithm prose covers reset/NMI synchronization, inline dispatch, controllers, PPU commands/queue, packed decimal arithmetic, game/menu progression, player/spray/collision, crawler/Kong/flying enemies, projectile aiming, plants and audio. Other continuations explain exact shared state mechanics with tentative family roles. Data/image boundaries retain consumer evidence and honest format limitations. CPU data aliases are separate from physical source labels.

`review.json`: all 69 scaffold records and 258 routine/structure units reviewed for readability with source locations and physical ranges; final editorial audit remains pending. The scaffold and frozen artifacts are unchanged. Source keeps all assets local.

Fresh final verification: byte_identical=true; ROM SHA256 034848e14c432a0ef4ee32fb0074d2783365d8054ce7cff507c2ff316464fc6c. `verification.json` contains exact source hashes. `reading-after.asm` refreshed after final source changes. A first intermediate build exposed the difference between physical incbin labels and CPU aliases; corrected in source and subsequent builds passed. No toolkit bug or toolkit edit.

Unresolved meanings and concrete structural concern: `uncertainties.md`. Most notable is CPU [$CE3B,$CE52), physical [3659,3682), currently Code but read as platform triples by $CDD5; preserved for independent review. No redirect, audit, publication, cleanup or archive run.
