# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · complete current-source review

Input pass-001. The frozen map and state match their current copies. Reviewed all 310 scaffold ranges and 838 units covering the 131088-byte image, including seven explained unknown gaps. No pending classified ranges. The 672 code units cover the four page views, including repeated mapper and interrupt paths. The [source](source/game.asm) now connects frame and object dispatch to names, separates world coordinates, screen projection and OAM, identifies the stack transfer and patchable RAM routines, and describes audio commands, scene records, score conversion and graphics streams. Table notes list indexed fields or vector destinations. See [uncertainties](uncertainties.md) for tentative interpretations and C1-A.

Fresh [verification](../analysis/r1/commentary-verification.json) matched every byte. Source SHA-256 0330f1303aeca9c685c029402121363456990deac4cf794452855f3f82d1f8cc. [Reading copy](reading-after.asm) refreshed. Final editorial audit remains pending. Preserve source and review directly on future rounds. The [first-round editing scripts](../analysis/r1/editor/) are specific to this baseline and would replace local edits if rerun.
