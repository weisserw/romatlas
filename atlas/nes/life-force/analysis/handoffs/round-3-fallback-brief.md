# Round 3 brief: user-authorized fallback for the last two bytes

Input checkpoint: pass-002 (1ff4ec8f...). The coordinator recomputed the unknown complement from analysis/state.json:
exactly [[82480,1],[126845,1]], 2 bytes, no overlapping regions. This matches the range the user named.

**Authorization.** The user explicitly allows a batch exception to structural proof, for these two bytes only:
annotate them through the supported API as generic Data, meaning unknown, provenance Manual.
It is a fallback, not a finding. The round 2 rejection review still stands: neither code nor data is proven,
and an unreferenced RTS is the likeliest reading. Counts must always show the fallback separately
(131086 bytes classified by evidence + 2 bytes by fallback = 131088).

**Not authorized.** Other ranges, invented semantics, new open-ended redirect research, toolkit changes,
archiving, publishing, deleting the workspace.

**Order.** Disassembly worker (annotate, save, export, validate, checkpoint pass-003), then commentary worker
(fresh baseline from pass-003, prior commentary preserved under analysis/round-2/, final review, strict audit).
No redirect pass: nothing is left unknown and the user excluded further redirect research.
