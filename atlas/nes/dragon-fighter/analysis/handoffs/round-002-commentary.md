# Round002 commentary — current-source readability complete

Input pass-002; map/state/current/checkpoint SHA256
`f6977166cd53ae6c6051fcb83b743d0aa0e6d6fafe7a9a5e2d37d5c07b1b169f`.
ROM classification remains incomplete:226983/262160 classified;35177Unknown in118intervals.

All1158 physical scaffold entries reviewed:627Code,380Data,32Image,1Text,
118explained Unknown. All1013 functional units reviewed with physical ranges,
source locations and bank/view context where supplied. No remaining or deferred
current-source readability range. Final editorial/archive acceptance remains pending;
terminal audit was not run.

Entire prior commentary is preserved at
[prior-commentary-pass001](../round-002/prior-commentary-pass001), source SHA256
`82b734ec6d4dae3b2796795626d082b42db5e2621ac3b34d87659990e0d6bff1`.
Supported fresh preparation preceded physical-range carry-forward:667 exact classified
source blocks/734 exact scaffold reviews retained, with valid prose/names/credit.
All5850 new Code and56113 new Data bytes, changed Unknown splits and affected
boundaries/dependencies were reviewed. [Prior tree manifest](../round-002/commentary/prior-tree-manifest.json).

[Source](../../commentary/source/game.asm) explains the guardian20-state graph and
projectiles; signed-magnitude entity motion, collision/knockback, allocators/default
columns and six-byte spawn stream; independent bank6 sprite clipping/OAM mechanics;
sound loop/jump/return/envelope continuations; bank5 exported screen/title/input/retry/
sound-test/ending/credits routines. Added readable dispatch words, descriptors,
counted sequences, palette bytes and world descriptors with consistent CPU pointer
aliases distinct from physical IMAGE labels. Opaque sound/sprite data has bounded
role/uncertainty notes. Existing uniform slices keep valid credit and explain their
newly known containing structure. Shared RAM aliases distinguish gameplay timers,
credit pointers, figure state and sound selection. Stale affected “unclassified
continuation” prose was corrected; remaining such notes refer to current gaps.

Fresh supported [verification](../round-002/commentary/phase-verification.json):
ok=true,byte_identical=true. Final source SHA256
`52e1dbe8ae361c53afedb83dde2291c79322a07e25a8ede0263be19a86653deb`.
[Reading copy](../../commentary/reading-after.asm) refreshed after final source edits,
SHA256 `cf15ed59e1969e345f21dc665180be8229843748db8e4a8dcdd627dc0e4336f5`.
[Assessment](../round-002/commentary/assessment.json),
[review ledger](../../commentary/review.json),
[progress](../../commentary/progress.md). Frozen before source matches generated/pass-002;
ROM/map/state/checkpoint identities unchanged. No runtime-coverage claim was added.

Redirect should use [current questions](../../commentary/uncertainties.md) and the
[disassembly handoff](round-002-disassembly.md). Concrete remaining avenues are
actor initializers/produced type/substate domains; full-pool caller/count guarantees;
sound callback/figure-stream completion contracts; fixed indirect destinations and
mapper post-call state with explicit incoming-bank context. The guardian scenario
only establishes saved artificial substates0/1/2, not natural defeat/full-clear.
Original tune/effect/graphic identities and complete opaque payload grammars remain
uncertain; these are explained meanings, not unread classified source. Directory
bounds, palette payloads, six-byte spawn advancement and page-descriptor schemas are
resolved and should not be re-opened on the older pending premises. Last two stages'
25descriptor records do not prove25map pages. No terminal-exhaustion claim.

No toolkit issues found; [persistent report](../toolkit-issues.md). No structural,
ROM, toolkit, cleanup, archive, publication or download changes. Internal state,
source/assets and traces remain local.
