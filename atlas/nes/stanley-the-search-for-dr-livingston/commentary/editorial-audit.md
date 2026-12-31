# Editorial audit

Round 2 is current and comes first. The round 1 text below it is unchanged history.

# Round 2

Result: reviewed. The source rebuilds the ROM byte for byte. Map: 262156 bytes evidence-backed, 4 bytes user-authorized fallback, 0 unknown.

## What was read
- The three fallback notes, against the ROM bytes, the neighboring code and `analysis/handoff-r1-redirect.md`.
- Every stretch of 22 or more instructions without a comment that `tools/scan.py` lists (120), with the comments next to it.
- In full: ApplyCheckpoint, RunDialogScript, SpawnPlatforms, UpdatePlatforms, ScanSpawnColumns, LoadRoom, DrawMetatile, SetAttribute, FetchMetatile, UploadColumn, TryBreakTile, ProbeTerrain and UpdateDynamicTileSlots.
- The rest of the source was carried over from round 1 and not read again.

## What changed
- The 4 bytes are described as a fallback, with no label and no meaning.
- Two statements were wrong. UpdateDynamicTileSlots does not keep an entry for the next frame when the upload queue is full; it gives the entry up. The override search in FetchMetatile does not always prefer the newest entry; its comment and the RAM note for tileOverrideCount are corrected.
- 11 stage comments were added: OpenDialogColumn, SpawnPlatforms, UpdatePlatforms, MoveProjectileX, SpawnEnemies, SpawnPickups, LoadRoom (2), UploadColumn, UpdatePlayerControl and CheckTriggers.
- Comments in ScrollLeft, LoadRoom (palette) and UpdatePlayerControl (stone head room) were made more exact. A duplicate in SpawnPlatforms was removed.
- Numbers became names: seven table or buffer pointers in eight places, one event number, and the scratch name for the fine scroll in SpawnPickups.

## Not done
- Everything listed under "Not done" in round 1 still applies.
- 118 long stretches without a comment remain. They were read this time and judged clear, or are repeated code that is explained at its first copy.
- The two wrong statements were found in a partial read, so a few others may remain.

# Round 1 (history)

Result: reviewed. The source rebuilds the ROM byte for byte. The map was not changed.

## What was read
- All code in PRG banks 1, 3, 5 and A-F, in full, with every hand-written comment compared with the instructions and tables it describes.
- All 874 hand-written comments that contain a number. The other 444 comments with numbers are generated from the data by `tools/names.py`; the generating rules were checked, not each comment.
- `ram.txt`, `const.txt`, and the type and room lists of all CHR pages.
- The 10 corrections from the redirect phase. All are applied.

## What was wrong
- 79 comments on code and tables, 60 of which contain a number. The number itself was not always the mistake.
- By bank: 1: 1, 3: 1, A: 4, B: 5, C: 9, D: 11, E: 13, F: 35. The redirect corrections in 3:B1D2 and D:A084 are included.
- 4 RAM descriptions (scrollStep, playerVelX, hoistState, playerPageY) and 3 CHR page descriptions.
- One generated wording, repeated for the slope lists: the first field is the column before the range.
- Misleading names: two enemy routines were swapped (UpdateChargingBeast, UpdateTempleBurrower). Also renamed: item_use_end_step, climb_exit_tables, PlayerStatePullUp, STATE_PULL_UP, STATE_CLIMB_GRAPNEL, BurrowerContact and several local labels.
- The counts come from comparing the notes before and after the pass. Additions, rewordings and moved comments are not counted as wrong.

## Other edits
- Comments that stood one instruction or stage off were moved, in LoadRoom, UpdatePlatforms and similar places in every code bank. Duplicates were merged.
- Stage comments were added to thin routines, mainly terrain probes, pickups, the gnat swarm, uploads and the vine code.
- `uncertainties.md` and `analysis/gameplay.md` were brought in line with the corrected findings.

## Not done
- Metatile, property, terrain, metasprite, compressed picture and sound bytes were not compared one by one with their descriptions.
- Long stretches without a comment remain (listed by `tools/scan.py`). They were read and judged clear from their names.
- Comments were checked by reading. No new emulator runs were made in this pass. Sound was not listened to.
- Labels stored in the phase 1 map keep their old names. `review.json` shows them under `phase1`.

## Unknown bytes
Four remain: A:8B29-8B2A, B:B3EA and E:DAD0. The evidence and the open alternatives are in `uncertainties.md`.

## Change after the pass (coordinator)
- The source quoted the game's text as string literals, which the archiver rejects. The 125 message texts are now image references, each with a short paraphrase from `commentary/notes/messages.txt`; `review.json` uses the same paraphrases. They were written from the decoded texts.
- An archive dry run in a temporary directory (recipe, restore, verify) then gave the exact source and a byte-identical ROM. No archive was made.
