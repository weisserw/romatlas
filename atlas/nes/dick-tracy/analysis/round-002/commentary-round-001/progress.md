# Round 001 commentary complete

Input checkpoint: maps/round-001-disassembly.json, generated/round-001-disassembly; authoritative analysis/state.json. Frozen comparison: commentary/baseline.json, phase1-state.json, before/ and reading-before.asm. Baseline map matches maps/current.json exactly.

Output checkpoint: commentary/source/game.asm plus symbols.inc and existing local image/layout/mapping files. Refreshed reading copy: commentary/reading-after.asm. All generated source/assets stay local.

Read all 5,429 classified instruction regions (12,312 code bytes), all 24 classified data regions (998 bytes including header), and all unknown source boundaries. Added 471 purpose/control/fragment boundaries, 242 hardware/RAM symbols, and 495 reviewed contiguous routine/structure units. review.json retains its unchanged 5,614-entry physical partition, with reviewed source locations and summaries. Covered audio streams/envelopes, object dispatch/animation/movement/collision, sprite rendering/bounds, screen decompression and graphics loading, map rows/columns/attributes/spawns, controller/NMI/reset, scenes and transitions, text decoding/font generation and UxROM bank selection.

Principal routine and branch labels replace address-only names where mechanics are established. Operands consistently use hardware, RAM field and shared pointer names; unresolved aliases/bytes remain numeric. Source notes explain physical-bank context, scratch overlays, unknown gaps, the BIT/LDA overlap, data formats, dispatch stubs, transfer acknowledgements and uncertainty. Generic data uses the prior bounded evidence, without invented asset semantics. uncertainties.md contains the remaining redirect questions.

Verification: fresh commentary.py verify passed byte-identically after correcting an internal routine/RAM name collision; commentary.py read refreshed reading-after.asm. ROM SHA256 remains cd5735e630c9408e39f2bd0e471b32ff7b1305cedc9922935d03a8bcf7336f02. Source SHA256 game.asm = 9946286171a207d80bb2d21b504bd51730ede3fa579605489db01814221a90be; symbols.inc = 51d39bf101b2b5f0a49043176289ba845c6478503d1705778e65453c5f9d77cc. Verification report: commentary/verification.json.

No remaining classified-source readability backlog or deferred classified ranges. This is current-source readability completion, separate from whole-ROM classification (10.15%, 117,778 bytes unknown). Final editorial/archive audit remains pending for the coordinator; no final audit invoked. No toolkit edits/issues, publication, archive, deletion, cleanup or commits performed.
