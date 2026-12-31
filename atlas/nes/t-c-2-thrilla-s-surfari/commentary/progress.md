# Round 2 commentary complete

Pass-002 [map](baseline.json) and [state](phase1-state.json) match the active files at 64f72b96bb8126e6e751db7d056e94a1a23eadc4dd3ba864408bfadbc27604bd. The [entire first round](../analysis/round-1/commentary/) is preserved. Matched all 975 prior classified ranges by physical offset, length, kind, evidence and views. Compared the 11,444 prior instruction operands with their reviewed versions in order. Two table references acquired the new floor and camera names. Preserved the earlier prose and rechecked affected paths, including new vertical-only, single-selector and immediate blanking entries.

[Review](review.json) covers 1,086 classified regions and eight explained unknowns, 1,447 units. The 111 added ranges supply 1,618 instructions and 2,441 data bytes. Totals are 26,891 code bytes across 13,062 instructions, 235,254 non-code bytes and 15 unknown bytes. No classified work deferred. This is a static readability review. No new execution or classification claims. [Final editorial acceptance](editorial-audit.md) passed with all 1,094 entries and 1,447 units reviewed.

| Source | Reading copy | Checks |
|---|---|---|
| [Force scaling](source/game.asm#L3271) | [4335](reading-after.asm#L4335) | Magnitude bias, paired shifts, ceiling and sign restoration |
| [Type data](source/game.asm#L6396) | [7460](reading-after.asm#L7460) | Nine property columns, first accessible indices, defaults and separate behavior word for type zero |
| [Contact rules](source/game.asm#L6576) | [7640](reading-after.asm#L7640) | Participant order, negative delimiters, requests and callbacks through [damage](source/game.asm#L6968) with live carry across banks 6 and 7 |
| [Actor scripts](source/game.asm#L7049) | [8113](reading-after.asm#L8113) | Named tokens and operands, shared targets and five trailing zeros after exit or removal. Followed [type 21](source/game.asm#L8581) through transfer gating, tracking, projection and primary action |
| [Fixed copy](source/game.asm#L18148) | [19212](reading-after.asm#L19212) | Local branches and absolute calls into pair three, also checked [clamp](source/game.asm#L17629) and [partial release](source/game.asm#L20260) |
| [Row dispatch](source/game.asm#L19772) | [20836](reading-after.asm#L20836) | Both return-byte tables and all 32 width choices, including four entries at the longest suffix |

Inspected uninterrupted reading-copy spans, including unrolled queue, row, attribute, palette and image transfers. Clarified repeated area checks, quadrant exits, pose and speed dispatch. Rechecked [stream and copy evidence](../analysis/r2check.py). A rebuild caught a skipped type-zero behavior word during table expansion. Restored it and checked all 25 entries. [Final verification](verification.json) returned byte_identical true for a9880bb4dc249b0d191c2e6deea0c61cfb8b52f5e4c86db21f26af354d328cb5. Refreshed [reading copy](reading-after.asm) afterward. No toolkit issues. [Remaining limits](uncertainties.md).

The local editing scripts and notes depend on this baseline and the preserved first round. Preserve the actual source and its local assets when carrying review forward.

Final pass consolidated repeated script headers, grouped shared type and action selectors, clarified varying delays and retained shared format notes at their first use. Updated source links and inventory locations. The [audit](audit.json) passed with a fresh byte-identical rebuild and refreshed reading copy. No editorial work remains on this baseline. The eight residual physical gaps retain their unknown classification.
