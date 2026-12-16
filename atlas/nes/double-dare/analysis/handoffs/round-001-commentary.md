# Round 001 commentary handoff

Current-source readability complete; ROM **incomplete**. Next phase: redirect.
No redirect, final audit, archive, publication, toolkit modification or cleanup run.
Input/game.nes, analysis/state.json and maps/current.json unchanged.

Scope: all 846 classified regions / 29,045 bytes (Code15,065, Data11,487,
Text2,493). All 6,653 emitted instructions have functional context in 246
individually written routine/fragment contracts, with consistent bank-aware
symbols, hardware/RAM fields and descriptive branch entries. All classified data
has format/consumer or honest generic-role notes. All 299 unknown ranges have
boundary/uncertainty notes; **233,115 bytes remain unknown**, classification11.08%.
The 1,145-entry review scaffold is intact; no classified readability gap remains.
Unknown review credit covers boundary prose only and never classifies bytes.

Readable source: [game.asm](../../commentary/source/game.asm),
[refreshed reading copy](../../commentary/reading-after.asm),
[scope and examples](../../commentary/progress.md),
[review ledger](../../commentary/review.json),
[functional unit inventory](../commentary/units.json).
Examples explain name keyboard bounds/END validation, 22-column word wrapping,
36-tile copy versus per-tile $ff preservation, portrait RAM operand patching,
audio pitch/envelope commands, OAM metasprite emission, Gorilla frame/motion
and fixed-point four-band course parallax. Unknown meanings/tails are local prose.

Fresh final [verification](../../commentary/verification.json): byte_identical true.
Source SHA256 b0f1285c4c1af288d13c787084d135b52fe3ed67d34b598afb7cb4e8bb993e00.
[Integrity](../commentary/handoff-integrity.json) confirms source-bound verification,
reading body with standard wrapper, unchanged ROM/map/state. Input SHA256 remains
8db66842bc72b741d2d5052d2bade370859e3fe5ee7c37ba2e17e5cbd98ad26f.
Final editorial/archive acceptance remains pending; no final audit was run.

Priority finding **C001**: bank1 CPU80CE / physical[32990,32991) is Static Code
(KIL byte) but is the graphics pointer-table base used at8022/8027; bank6
CPU80B9..80BE / physical[196809,196815) is Static branch/unofficial Code but is the
pointer-table base used at800D/8012. Effective PRG slots[4,5,6,7] and[24,25,26,27].
Both tail loops can fall through there only on source-high-byte wrap. Competing
interpretations: pointer data swept into code versus intentional dual-use/trap.
Current classification is preserved pending correction review; semantic review
does not settle structure. [Exact primary evidence and bounded next check](../../commentary/uncertainties.md),
[annotations/prefixes](../commentary/structural-conflicts.json). Investigate the
narrow overlap independently of full-table extent; natural reachability is not
required to establish a consumer-backed data role.

Other unresolved work: retain prior R001-L07 compressed-question decoding,
R001-L08 connected handlers and R001-L05 physical-choice acceptance/initialization.
Unclassified RAM templates have identified copy origins and operand-patching
mechanics, but their bytes are not automatically code. Generic uniform runs keep
unresolved purpose; printable text does not classify adjacent controls. Audio
instrument/animation identities and all eight obstacle mechanics remain partial.
Use existing scenarios/evidence; no gameplay reruns occurred in this phase.

Toolkit: no new findings. Existing NES-001 confirmed documentation/API mismatch,
buttons-array workaround tested, zero blockers; [report](../toolkit-issues.md).
No live emulator process needed. Free disk28GiB, scratch64KiB, round evidence710MiB;
no evidence cleanup. All generated source/assets remain local.
