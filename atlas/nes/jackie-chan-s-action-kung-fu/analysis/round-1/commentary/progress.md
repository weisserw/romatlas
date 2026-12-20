# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 — pass-001

Reviewed 1,146 scaffold regions including every classified byte and ten unknown spans. 785 named units include 648 code units. The inventory splits spanning units at evidence boundaries, yielding 1,510 records. All 40,298 code bytes have unit coverage. Final editorial review remains pending.

The local listing names actor fields and camera state, documents pose and movement lists, explains inline dispatch and synthesized returns, and separates mapper writes from ROM reads. Follow RunObjects, MoveByHeading, EmitActorSprites, ResolveActorTerrain, ServiceBusyFrame and DecodeSoundCommand. RAM names identify common uses and may be reused in other modes. Some branch labels are mechanically derived from local effects and tests. Interpretations of encounter phases, pickups and scene behavior are provisional. See uncertainties.md for the redirect and unresolved formats.

Fresh verification matched the original SHA-256 fc9a9d84147840282842105777a15a9be540c6343098b3a92700320c2ad6c791. Refreshed reading-after.asm from source/game.asm. No classified ranges deferred. The historical batch helper in ../analysis/r1/edit.py is specific to this baseline and rewrites the local listing and review. Do not replay it over subsequent edits.

### Round 1 follow-up before redirect

Reviewed 370 distinct direct JSR destinations. All 369 classified entry points now have named commentary units. BusyAudioEntry remains a CPU alias for the unresolved bank 13 entry. Checked shared targets for misleading incoming conditions, replaced instruction concatenations with destination effects, and aligned constants for action tests and stores, hit masks, actor limits, PPU commands and the eleven shared actor services. ApplyDamageException documents the single type checked by this path. ContinueHitRecovery covers the common exit for new hits and prior recovery.

Confirmed the 1,510 updated unit locations and coverage of every classified instruction byte. Reverified the unchanged ROM digest and refreshed the reading copy. Revised game.asm SHA-256 d1047915f80845e831dea11432dc293392f894624fd16bba197fd7da602491ad. The local refine.py helper was a one-time edit to the preceding batch.
