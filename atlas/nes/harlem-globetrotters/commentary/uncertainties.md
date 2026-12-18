# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 · pass-001

* The [five possible returns and one possible CLI](../analysis/investigation.md) have local source notes at physical $151EB, $15F28, $16073, $1AF39, $1C010 and $1D6C1. Four returns follow complete returns, one follows an unconditional jump. The reset copies jump to the byte after the possible CLI. None has an established entry. Review of direct branches, inline continuations, dispatch words and nearby routines revealed no additional caller.
* The direction, statistics and sound handlers have finite dispatch tables. The play command guard permits more indices than there are established handler words. The twenty play directory words point at seven distinct starts within $ACEB–$AD17 on page six. Ten command handlers occupy $AD18–$AD2B. The following tip initializer is independently supported. Keep the two counts separate.
* Display directory entries without a known selection have size and layout descriptions. An exact screen, artist's intent or unused status cannot be assigned from a matching length. The data at court addresses $9342 and $9DC8 still lack identified readers. The [sample extents](../analysis/redirect/r1-boundaries/details.txt#L224) include $FF fill and, for selectors 1 through 4, 44 bytes of startup code on the starting page. Natural playback and the intended sound remain unconfirmed.
* Shot animation names describe movement and selection conditions. The special moves' official names, every pose variant and the precise purpose of trailing curve values remain uncertain. The [statistics frame](../analysis/d1/end7.png) supports the order of all ten rows. Extra-controller detection is inferred from the three serial groups. No four-controller play or new runtime reachability is claimed.

## Final acceptance · audio limits

The fixed pitch data hold twelve descending periods. No clamp protects upper-nibble indices 12 through 15 from reading code. The sound directory has 24 supported words, despite a guard at 100. Three bytes before the earliest header do not have an established purpose. These limits describe the stored layouts without claiming that any unsupported index occurs during play.

## Round 2 · pass-002

The six bytes above are now [manual Data entries](../analysis/d2/handoff.md) by user decision. The [prior boundary review](../analysis/coordinator-review.md) still applies. Neither code versus data nor reachability has been resolved by this change. All other limits above carry forward.
