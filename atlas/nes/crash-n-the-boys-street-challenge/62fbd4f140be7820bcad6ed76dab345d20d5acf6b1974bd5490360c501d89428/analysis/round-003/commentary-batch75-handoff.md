# Round003 commentary — current-source readability COMPLETE

Same commentary phase resumed from batch70, physical123648 CPU E2F0. No preparation or source regeneration occurred. Structural checkpoint remains pass-003:262142/262160 classified,18 unknown. Frozen baseline map and phase1 state compare equal to maps/current.json and analysis/state.json.

All803 frontier sections are reviewed (38962Code+23131Data bytes), all2113 full-ROM scaffold entries and2199 discovered units are reviewed. Exact remaining ledger is empty; affected-prose queue is fully reconciled. Current-source readability is complete. Final editorial audit remains pending and was not run; whole-ROM classification remains incomplete by18 bytes.

Batches71–75 finished event initialization/frame/completion pipelines, result participant/pair selection and display announcements, pair normalization/ranking/decimal awards, bounded palette directories, controller/PPU/CHR helpers, bank stubs, partial-NMI context and startup, DMC tail and packed non-code suffix. Prior valid prose/review was preserved. Meaningful independent helper entries have compact units in commentary/review.json.

Primary-byte corrections are reflected in current source and inventory:
- E6E6 (physical124662) silences sound and busy-waits at CMP0047/BEQ E6EE until the interrupt frame counter differs, then RTS. E6F4 separately dispatches result state through26 words. Earlier batch70/71 handoff wording conflated these entries; see commentary/uncertainties.md.
- E372 still skips the path6 call and slot-zero decision, joining E37B; E2C7/E2D0 correction retained.
- E6C7 data supplies actor12 height, not animation frames. ED43 enters mode5/state1. F0F5 conditionally clears terrain-action parameter0359, not the frame byte. Event2 state7 is E48C, after the E489 return. F4F0 starts the page fill after the rendering-enable branch.
- FBBB container is seven layout directory pointers plus15 handler words, not a flat22-handler directory. F12F palette container has32 background/23 sprite directories and bounded secondary lists/color payloads.

Fresh final byte-identical verification passed; reading-after.asm was refreshed and key event/frame-wait/result/ranking/PPU/startup entries inspected. Verification binds game.asm SHA25672c88547c8039fda807ed57187e30b1f20273e06bb24f0ee186da440a924e79f and symbols.inc SHA25627201fbb6a34e11eee39004ce3ca0f1dc690e4d5fd77f51e9a98563b340ac9f6. Original ROM identity remains62fbd4f140be7820bcad6ed76dab345d20d5acf6b1974bd5490360c501d89428.

Unresolved game meanings remain ordinary local prose: natural result progression and some route/ranking intent, unchecked caller selector/index contracts, DMC sample identities/natural use and the generic packed suffix consumer. Unknown intervals retain honest role/boundary notes. These are not skipped readability work or invented classification.

Evidence: commentary/source/game.asm, commentary/source/symbols.inc, commentary/reading-after.asm, commentary/verification.json, commentary/review.json, analysis/round-003/commentary-assessment.json, commentary-frontier.json, commentary-remaining-ranges.json and commentary-affected-prose.json. Free disk30GiB; reusable scratch72KiB. No ROM/map/state/toolkit edits, runtime probes, redirect, audit, deletion/cleanup, archive or publication performed.
