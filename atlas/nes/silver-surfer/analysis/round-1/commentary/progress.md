# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Round 1 in progress. Prepared byte-identical baseline pass-001. Fixed program pair notes and shared memory definitions in analysis/c1 are staged for application. All regions still pending build and review. No audit.

Fixed-bank milestone. Source for physical [114704,131088) includes RAM and register names, branch and routine labels, control-flow and data comments and both unknown notes. Byte-identical verification passed, source hash 99e594f03c93e590de43917a26b0d178181962f8dfa1831189755d885b085313. Low-bank call names, constant polish, review records, read and final verification pending. Remaining physical [0,114704) and [131088,393232).

Game pair milestone. Source [16,16400) now covers section loop, playfield, collision, selection, passwords and cutscenes. Verification passed source hash 4b6a286806dac257c180a553e00716b82e30b9ca352d238288e14b38162fe4d2. Remaining header, [16400,114704) audio and packages, [131088,393232) CHR, constant and table polish, full inventory and handoff.

Audio milestone. Verified hash 23aaaf3eba15998f7f1cb62cbac6b0dd0d5912b037a55a77e119eb2cf1d99e8f covers code in all five PRG banks. Remaining header, packages, CHR and polish plus inventory and handoff checks.

## Round 1 handoff • current-source review complete

Input pass-001. All 979 classified regions and both unknown ranges have source comments and review records. The 981 scaffold entries retain their original IDs and physical extents. [Inventory](review.json) has 1,338 unit records, split at region boundaries, with source locations and storage or execution context. Coverage checks account for 393,232 bytes, including 24,940 code bytes and 12 unknown bytes. All branch and direct transfer targets are named. The 30 overlapping BIT entries keep their alternate instruction notes. No current-source ranges deferred.

[Buildable source](source/game.asm) and [reading copy](reading-after.asm) include names for the shared video, actor, sound and mapper state, contextual aliases for reused fields, 52 inline display records, and split dispatch tables. Examples include [the audio RTS dispatch](source/game.asm#L5557), [PRG and CHR package loading](source/game.asm#L12103), and [distance keyed events](source/game.asm#L17696). Reference [uncertainties](uncertainties.md) for the text vector correction candidate and remaining questions. The current map and state still match the frozen baseline. The editorial audit remains pending for final acceptance.

[Final verification](verification.json) passed byte-identical with input SHA-256 e29f1cb84391e799275059f3620cafe4ed40768e0eedfbaca08936ce9dce3008. Source SHA-256 4a39aace406322a466efdc39f81dd6c9dd67d62b57a2862f010b1590d9b5f6ad. Refreshed reading copy SHA-256 513d322c9e078f792491c6401d304096038ce96a5f699787b1b2f7fe1a168809. Local staging records in analysis/c1 are historical. Free space 21 GiB, scratch 12 KiB.

### Carry guidance

Compare the frozen map and state before the next commentary pass. If changed, preserve this entire commentary tree under analysis/round-1 before fresh preparation. Match source blocks by the physical range markers and verify execution views, adjacent dependencies and symbol references. Retain matching comments and records, remapping line locations. If the text control range becomes data, replace the apparent opcodes and the temporary high-column equate with seven low and seven high expressions for the ordered targets in uncertainties.md. Preserve both existing names referenced by DecodeTextToken. Recheck its cursor branches and handler entries. Revalidate any changed title or IRQ boundaries separately. Verify and refresh the reading copy after edits.
