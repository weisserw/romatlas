# Handoff: round 2 commentary and editorial review

- Result: finished. The strict audit passes: 2102 regions, 1417 units, byte_identical true.
- Input: checkpoint `pass-002-fallback`. Map: 262156 bytes evidence-backed, 4 bytes user-authorized fallback, 0 unknown. The map was not changed.

## Carried over
- The round 1 commentary is preserved in `analysis/round-1/commentary` (66 files, checksums compared before the old directory was replaced).
- `commentary/` has a new frozen baseline. Notes, tools, source and review were carried over by physical range. With unchanged notes, the new source differed from round 1 only at the three fallback ranges.
- In review.json the three Unknown entries are now `region-2100` to `region-2102` (Data). All other entries and units keep status, summary and basis; line numbers are updated.

## Changed
- Fallback notes: `commentary/source/game.asm` lines 15649 (A:8B29-8B2A), 19867 (B:B3EA), 34581 (E:DAD0). No label; not proven; code versus data stays open.
- `tools/review.py` gives these entries their own basis ("Not proven ...").
- Two wrong statements from round 1 are corrected: UpdateDynamicTileSlots with a full upload queue (line 39666), and the search order in FetchMetatile (33763, plus tileOverrideCount in ram.inc).
- 11 stage comments added: lines 16163, 19537, 19647, 21754, 22880, 28391, 33331, 33342, 34039, 36168, 40697.
- Seven raw pointers (eight places), one event number and one scratch cell now use names. Three comments made more exact, one duplicate removed.

## Really read in this round
- The fallback ranges and their neighbors, the 120 long uncommented stretches from `tools/scan.py`, and 13 complex routines in full (listed in `commentary/editorial-audit.md`).
- The rest was not read again; it relies on the round 1 review.

## Hashes (sha256)
- input/game.nes: 9afad1ad4b0537f6c872b84bed3b87e121bfaff3e04c11f60748a1385071b855 (unchanged)
- map and state: fd6d34ac2dbf0c0b9de9dd548ced04ceea81fc5347d126e64ec63be8d9392990
- game.asm: ceac9a358634764a9ef612a83879f3eac0b55a0ab7a938e76e5ac859cc261d99
- ram.inc: 56d6d0c09e9dc67352b043f4514e06b0fc269a62d59e11554e1850106d0835c6
- constants.inc: 1ce19886292d1ca8e7bbaf8d094cfc9d92027d12a1f035b4b6eb98bded288c55 (unchanged)

## Limits
- The round 1 limits still apply: bulk data bytes not compared one by one, sound not listened to, no new emulator runs.
- The two corrections and the two new behavior notes in `uncertainties.md` come from reading the code, not from experiments.
- Since a partial read found two wrong statements, a few others may remain.
- No archive or archive dry run was made. The source still has no quoted game text. `archive-options.json` lists only the round 1 handoffs.
