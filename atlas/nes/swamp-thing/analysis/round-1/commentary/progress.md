# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Fixed pair stage pass recorded in analysis/c1/notes, keyed by 16 KiB pair and CPU address. Includes renderer, sprite and actor pipeline, collisions, mode scripts, player, HUD, pause and decoder. In progress. All review entries pending assembly integration and checks. Replay helpers in analysis/c1 read the frozen before/game.asm, graph and existing review only. Next integrate names and annotate pairs 0 through 6 plus header and CHR, verify and review reading copy.

Batch 1 integrated. Fixed pair stage explanations and shared RAM symbols in source/game.asm verified byte-identical via commentary.py verify (source c3a33aec66b96ad843cc88f48fc3799cd1c3add2c645d3259ce8278685354a16). Header and CHR, unknown boundary notes and replicated stubs included. All review entries remain pending. Next annotate switchable pairs 0, 1, 2, 3 ($8000..$bff1 CPU per pair) and resource data 4,5,6. Then check names, read, review and verify. analysis/c1/integrate.py write patches only against the saved current version, preserving manual edits via an equality guard. analysis/c1/show.py pair start end uses hex CPU bounds and compressed opcode display (L/S A, X/Y load, J call, G jump, ? compare, i INY). Notes file uses @pair then CPU label-or-dash prose. RAM file uses hex CPU base then names in byte order.

Batch 2 added pair 3 audio, camera and lane motion and coarse resource blocks 4–6. Verification byte-identical (source 6fdd4c26df05e4a35fa1cf51431ec70254b85fc2fbb0180ff2ed5c8f115e0ac9). Next pairs 0 through 2 inclusive then cross-check integration and review. Branch at 3:$80bb named in notes, pending integration.

Batch 3 pairs 1 and 2 stages integrated and verified byte-identical (source e3902c54e11819bfb442912a75bddb129f3ed9bddc1087900f731ebfffd476b9). Remaining pair 0 $8000..$bff1, symbol checks for new labels and aliases, inline record descriptions, selector entry names, reading and inventory. LocalSwayPhase queued in notes.

Batch 4 forest and lab stages integrated, verified byte-identical (source 1ff20cdfe33fe146a54174571afcc47d3d872448c866a38c77fb29b781da599e). Whole stage ledger now available. Remaining integration, secondary selector names, review and reading checks throughout. No final editorial audit.

## Round one handoff • pass-001

Current-source readability complete. All 1,279 physical regions and 1,648 review unit fragments have source references and summaries in [review.json](review.json). These include 36,982 bytes of code (17,348 instructions), 225,128 bytes of classified data including CHR and header, and boundary descriptions for all 33 unresolved intervals (50 bytes). No classified-source ranges deferred. The [map and state](manifest.json) have SHA-256 07c6803c6a5b2b2da164eaa6da2ca84feb531c17f9a7a84bc696ef7fd534303c. No structural changes or new execution claims. Final editorial review remains pending.

Expanded all 102 inline actor records, actor directories, eight event groups with 907 handler references, mode descriptions and scene steps. Added split pointer and register names, contextual aliases for shared RAM, stage explanations and indexed selector names. The reading pass found and fixed shifted zero-page labels, cross-mode aliases, the fallback award's stacked PC, missing quadrant packing detail and selector entry names. The long unrolled NMI transfers are described as fixed-size copies. Existing evidence for resource and data boundaries is in [pass notes](../analysis/d1/notes.md).

Representative checks in [source/game.asm](source/game.asm) and the expanded [reading copy](reading-after.asm) follow. Line numbers refer to source.

- [DispatchMode](source/game.asm#L30314) converts the mode to an eight-byte index, switches PRG, synthesizes an RTS and installs two callbacks. [ModeDescriptors](source/game.asm#L30588) shows all five triplets.
- [OpenMap](source/game.asm#L22297) splits planes and page tables. [PrepareRow](source/game.asm#L22768) clips and packs horizontal runs. [NarrowUpperLeft](source/game.asm#L23445) through [PublishRow](source/game.asm#L23625) merge the four palette quadrants and signal [DrainMapQueue](source/game.asm#L24231).
- [SwampEvents](source/game.asm#L14793) and [CheckScreenEvents](source/game.asm#L25081) connect row pointers, optional vertical tests, inclusive X and the synthetic return. [SpawnUpperActor](source/game.asm#L25692) handles allocation failure and the short coordinate sentinel before [resuming after the record](source/game.asm#L25835).
- [QueueVictory](source/game.asm#L6630) installs [the closing steps](source/game.asm#L6642). [CycleVictoryLines](source/game.asm#L6658) updates the text selector until the exclusive endpoint.

Fresh [verification](verification.json) byte-identical to ROM 83423caace3e85600182369a3f1d2e34a23dd768bde636afaf2cfa512c8a2f42. Source SHA-256 b62f52346ba43c971d98fea22937e91fe7d70f2ad35c1b0e8e7826b9e6423a32. Reading copy refreshed. [Redirect questions](uncertainties.md) include the audio callback, award fallback, overlapping modulation path, selector prefixes, transition ordinals and remaining isolated returns. No toolkit issues found, see [report](../analysis/toolkit-issues.md). No editorial audit performed.
