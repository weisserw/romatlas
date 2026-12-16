# Round 2 commentary handoff

**Complete current-source readability; next phase redirect. Final editorial acceptance remains pending.** No disassembly/redirect execution, map/state/ROM changes, toolkit edits, archive, publication or deletion performed.

Checkpoint round02-disassembly-b preserved: map/state SHA256 `748bd32ff8eaf2b9c069e2c96378be447f8674d83775de0422d3094d4b34bf99`. Entire prior commentary frozen under [round-2/commentary](round-2/commentary/progress.md) before fresh baseline. Carried 319 exact physical/type regions and valid explanations, with changed dependencies corrected and carried edits reverified.

Reviewed all current source: 16643Code/146799Data/410Text/98304Image, 599/599 scaffold entries,322 meaningful units. All167 newly classified Code fragments inspected/commented, internal routine and branch names added; shared player/resource/inventory/timer/speech fields and fixed-PRG table CPU aliases symbolized. Routines cover stage permutation, map mutation, adjacency, treasure/secret predicates, player/actor/projectile actions, rendering/RLE, audio/speech, tasks and raster work. Inline text/words/palettes and all changed tables described in source. CHR12..15 corrected to stage-container Data (117 directory words, eleven-byte headers/streams,497FF suffix); graphics restricted to CHR0..11. Request/max-player/permutation/record/display meanings separated; stale unclassified-gap claims removed.

Fresh [verification](../commentary/verification.json) `ok=true,byte_identical=true`; input SHA256 `4143483afe79c9f2b8acd8f85e3a5e9e62ff244af5e59e7aefe5ab8faf5f5c2b`; final source SHA256 `3584b7f2988c06839ac79e8f8a6fe4e08ea97583a69a6ca6149556c4e1998b90`. [Reading copy](../commentary/reading-after.asm) refreshed. [Progress](../commentary/progress.md), [review](../commentary/review.json), [uncertainties](../commentary/uncertainties.md). No remaining classified-source readability ranges or interrupted ranges.

Whole ROM remains incomplete:262156/262160 classified; four unknown bytes at physical122429..122431 (PRG14 CPUDE2D..DE2F,A61660) and128836 (PRG15 CPUF734,60). Source retains raw bytes with honest boundary/role notes. Redirect should evaluate discriminating static entry/consumer/role constraints under evidence-policy.md, reusing round02/review.md and prior redirect findings; no arbitrary-PC replay suggested. No new structural claim added by commentary. This is not terminal exhaustion.

Unresolved semantic names: individual stage flags, tile art, songs/speech identities, some event/property counters and visual paired-actor identity. Mechanical roles explained; static entry contracts do not assert every handler naturally reached. No ending or full compatibility claim. Existing natural/artificial scenario distinctions preserved.

Final editorial_audit intentionally pending; run final acceptance only after redirect. Toolkit unchanged/no issues found. All source/assets local. Disk24GiB free/scratch160KiB.
