# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

Physical intervals below are hexadecimal and exclude the endpoint. All three gaps remain Unknown. See [the source](source/game.asm) and [structural evidence](../analysis/investigation.md).

- $1572–1575, UnresolvedScrollTail at line 3498. The apparent SEC and branch would enter PreviousPlayer, which relies on candidate Y and the excluded slot in scratch RAM. Check for an alternate scan entry preserving both, or a separately bounded continuation of the speed table. The normal scan initializes both after the gap.
- $2426–2427, UnresolvedGuardGap at line 5742. The apparent RTS is skipped by a jump on one side and by a conditional branch to FollowCarrier on the other. Search for indirect exits or a one-byte return contract before treating it as code.
- $C22A–C22D, UnresolvedFrameGap at line 12333. The frame service ends before a possible jump into $5000. The installed hook uses the separate CallFrameHook entry. Check for a cartridge or alternate service contract before assigning the intervening bytes.

### Correction for redirect

The 144-byte Data interval $CA9B–CB2B, CPU $CA8B–CB1B in physical PRG bank 6, has an incorrect frozen label and rationale. The modulo test in [map1.py](../analysis/map1.py) catches it as SoundCommands_CA8B. ShowOpeningGraphic at CPU $CB97 loads $EA9E and $CA8B, then supplies width and height twelve to BuildSpriteGrid at $CA41. Its parallel reads put the second stream in OAM's attribute field. The 144 attributes exactly fill the interval and only use values zero through three. Check these operands and update label and evidence to OpeningSpriteAttributes in the next structural pass. No change to kind, extent or reachability is needed. The companion tiles occupy physical $EAAE–EB3E. The seven zeroes following them are not read by this grid and remain within the adjacent generic Data classification.

### Limits of interpretation

Player state names reflect dispatch effects and use by the clock, scoring and rendering routines. Exact player poses, cue identities, odds and accessory wiring have not been tested exhaustively. The repeated credit motifs do not establish a route that displays every copy. The duplicate audio image, alternate reset views, queued PPU transfer and bank-call contracts are described mechanically. Their availability in ordinary gameplay is unresolved. Page and scratch aliases in source identify local uses, including the boot-time writer later overwritten by the palette.
