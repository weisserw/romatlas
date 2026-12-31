# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

The [pass evidence](../analysis/investigation.md) covers broad payload boundaries and the bank-selector checks. Generic regions in banks 0–22 combine offsets and encoded objects whose internal boundaries are incomplete. Pattern pages describe storage, without a per-screen usage claim. Shared RAM aliases describe each observed or static operation. Names for health, contacts, actions and special actors reflect mechanics and remain tentative. See [NES-001](../analysis/toolkit-issues.md) for the unresolved cartridge-control mismatch affecting live saves and combat.

Questions for redirect, using physical file offsets with the 16-byte header included and the current listing's CPU views:

- Bank 25, [CycleBattleHandler](reading-after.asm#L4012), file 204848 ($32030), slots [30,25,unknown,31]. Test the even index cycle $2E through zero against 24 words beginning at $A1DB. Establish the initial index domain and inspect every candidate target with X=$BF and Y=0. Distinguish a supported even-domain entry from an arbitrary incoming byte.
- Bank 31, [DecodeVoiceEvent](reading-after.asm#L19533), file $3F769. Branches isolate $C8–$EF. Check the split arrays at $FA7D+X and $FAA5+X for this bounded domain, validate target blocks and account for X restored from the saved voice before dispatch. Audio service maps [30,8,9,31]. Do not assume the indirect jump returns immediately.
- Bank 26 [PanelDispatch](reading-after.asm#L5295), bank 28 [ScriptDispatch](reading-after.asm#L8519), bank 29 [TravelDispatch](reading-after.asm#L9834), bank 30 [DispatchInline](reading-after.asm#L14900). Pulling the return address and indexing by twice A plus one selects a word, including outside the caller's immediate block. Bound each call separately. Test ordinary framing and mapper effects independently for other calls, especially fixed service jumps. No new coverage claimed.
