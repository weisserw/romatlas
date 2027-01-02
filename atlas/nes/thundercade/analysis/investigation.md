# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001 evidence

No incoming lead IDs. [Scenarios](scenarios.json) and [gameplay](gameplay.md) separate natural and artificial routes. Diagnostic single-button fields ignored, see [NES-1](toolkit-issues.md). First 150-frame traced startup timed out at 30 seconds and was discarded. Short windows retain physical fetches and full contexts. Reproducible static work in [cfg](d1/cfg.py), [verification](d1/verify.py), [annotations](d1/classify.py), and [physical map](state.json). These are pass scripts against the original empty map, not a resume procedure.

Physical file offset for UxROM page b = $10 + b*$4000 + (PC & $3FFF). Pages 0..6 occupy CPU $8000..BFFF in even/odd 8 KiB pairs. Page 7 at C000..FFFF is fixed. The fixed code annotation view leaves the low pair unconstrained. Effective contexts are retained in the cited trace JSON. Header, constant bus values at C000 and NMI/reset vectors anchor this layout. C008 disables interrupts and clears state, C0B1 saves registers and transfers PPU/audio/controller state before RTI. Vector-only discover_context (5000 budget) yielded 191 candidates. Separate static discovery checks (15000 budget per group) agree on 288/43/341 candidates for pages 5/6/7 with no diagnostics. Local bounded direct CFG follows each physical instruction at most once using toolkit opcode lengths, conditional paths and direct transfers. No overlapping starts. Sole invalid speculative continuation F3BD follows task exit JSR C306 which clears the active task and jumps to scheduler. Indexed loads F36E/74/7E establish tables there. F243 and F253 call $8000 after E77B and E777 select pages 6 and 5, respectively. All mapper stores live in fixed code. Switchable paths use same-page targets and fixed services, with audio saving and restoring the current page. No execution of other pages seen in sampled windows.

C2C6 uses C3C5 stack offsets and C3D7 return words. Eight task words plus one resolve C400 CE60 F260 F268 F250 E320 EB00 F240, each fitting yield, looping or exit conventions. C965 dispatches five bounded menu entries with caller JSR and unconditional restart after return. C9A7 is a one-byte return at the fifth entry, matching both that contract and adjacent C9A8 independent checkpoint code. F0C6 dispatches the full low nibble through F0C9 to channel operations and common decoder paths. Bank 5 JSR 8040 jumps through doubled object type into 80A9..8188. First body 8189 starts exactly after 112 words. Repeated handler groups, register X indexed object state, matching direct shared tails, branches and exits, and absence of decoding conflicts support this batch beyond selected IDs. Analysis.pointers used only to resolve the words. For example 8189 seeds ten objects via 8211, then 81DB sets the same ending bit CFCD tests. The core scenario observed type 3B plus ten children. No claim every ID executes.

Independent static contracts (addresses in corresponding CPU views) include task delay C320 saving flags and registers like C33D plus NMI timers, C34C/C366 paired bit toggles joining C2FF, C6AF screen setup ending at CA5E, C9A8 bounded selector using D5F1 and C44C, CA4C/CAEB yielding release/Start waits, D331 threshold increments after DC09, D540 stopping player tasks then running palette and exit loops, DE00 testing controller Start, DE05/DE19 parallel FF-sentinel reservations with carry, DEE2/DF08 signed vector helper, DFF4 clearing fractional delta before DFAB, E001 integrating DF8F before visibility check E004. Bank 5 9323 wraps 932B, tests object X high byte then rejoins removal. Bank 6 8221 increments the renderer's $2A/B pointer, carries via BEQ and has balanced returns, bounded by prior RTS and directory base 8229. These are structurally supported without assuming actual callers.

For non-code, checked adjacent instructions and absolute indexed consumers in gaps, pointer and tile structures and FF boundaries. The first five pages contain aligned planar masks, dense repeated map cells and page-ordered events, with no viable transfers from known code. E859 switches map pages and E8DF/E9CA resolve graphics. EB6A uses EC03 six-byte descriptors. Bank 4 events follow two LE bases and D925 stride five. Bank 5 includes scripted demo input FA60, text and palettes. Bank 6 OAM builder reads directories via 8108/8132/814F. EF30 selects its audio section. Individual generic constants carry consumer sites in the map. Mixed graphics, terrain and audio blocks need not imply every trailing byte is selected. Uniform FF after FAF2 is generic since FA79 may index the edge. No unknown physical gaps remain. Reachability of dormant helpers, all event IDs and secret input timing remains unresolved.

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

| Physical 8 KiB bank | Code | Non-code | Classified | Unknown | Observed bytes |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| 0 | 0 | 8192 | 8192 | 0 | 0 |
| 1 | 0 | 8192 | 8192 | 0 | 0 |
| 2 | 0 | 8192 | 8192 | 0 | 0 |
| 3 | 0 | 8192 | 8192 | 0 | 0 |
| 4 | 0 | 8192 | 8192 | 0 | 0 |
| 5 | 0 | 8192 | 8192 | 0 | 0 |
| 6 | 0 | 8192 | 8192 | 0 | 0 |
| 7 | 0 | 8192 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 8192 | 0 | 0 |
| 9 | 0 | 8192 | 8192 | 0 | 0 |
| 10 | 4501 | 3691 | 8192 | 0 | 1482 |
| 11 | 4275 | 3917 | 8192 | 0 | 1496 |
| 12 | 533 | 7659 | 8192 | 0 | 514 |
| 13 | 0 | 8192 | 8192 | 0 | 0 |
| 14 | 6577 | 1615 | 8192 | 0 | 3041 |
| 15 | 4574 | 3618 | 8192 | 0 | 3304 |
| All | 20460 | 110628 | 131088 | 0 | 9837 |

All 624 internal regions carry evidence, 71 labels. Structural classification complete for this pass, pending independent review and commentary. The observed column combines natural and artificial sampled instruction bytes. 4,622 unique opcode starts, 9,837 bytes, including 3,043 starts and 6,308 bytes sampled without RAM edits. Other reachability unproven.

Validated internal map and portable export. [Pass 001 verification](pass-001-verification.json) confirms byte-identical [assembly](../generated/pass-001/game.asm) from [snapshot](../maps/pass-001.json), map SHA256 ef0cf4e6fdfe95742163ba22c74e15ab4357e894108b25bdeddba0f31d549184. Rebuilt ROM matches workspace SHA256 da3e007e38d9895dcb76f87a760d4834536e91b8bdb4dafeb8d7cd5bfe14856c. [Baseline](baseline-verification.json) verified separately.


The final fight shortcut skips map refresh history. [Defense](d1/defense.png) shows partial graphics, $AA=01, $65=00, $66=5F and the object type array at $055C began 00 00 3B 37 39 37 38 38 37 37 39 39 37. The handler group initialized even though the graphics are not representative. [Parade](d1/parade.png) shows delayed glyphs and sprites. No reliance on assumed natural progression. See [toolkit report](toolkit-issues.md) for the single confirmed input mismatch and workaround.

## Redirect 001

[Independent audit and evidence](redirect/r1-title/results.md) on pass-001 finds zero structural gaps. R1-wide-stop proposes correcting one byte of padding to data at file $13358. The near stop at $124A1 is already data. [Traces and routes](scenarios.json) include unmodified menu and checkpoint access plus artificial removal of ten defenses. The audit also distinguishes exceptional sprite and text pointer tails, verifies map layout counts and follows all audio streams. No map changes.

## Pass 002 disassembly handoff

[Independent checks](d2/check.py) verify [R1-wide-stop](leads.json) from [redirect 001](redirect/r1-title/results.md). The second base at file $12012 gives page four $A493. Both final $3C records at page $5E descending Y $98 call AllocateEvent then reenter D846. Carry propagates into the high cursor byte. D925 scales $02F1 by five, giving $B348 with that base. D911 checks page before Y, so a single FF stops the scan at normal world pages. [Artificial read](redirect/r1-title/wide.json) at cycle 28114458 confirms file $13358 on [8,9,14,15], with no drops. The uninterrupted FF run could supply this stop incidentally. Its observed role justifies Static Data region 625 WideEventStop and padding from $13359 through $1400F. No longer record or natural reachability inferred. [Near stop](redirect/r1-title/near.json) is already data at $124A1 after 233 records. Use of $124A2 uncertain. Lead closed.

[Edits](d2/apply.py) also correct the FF termination claim. Starting from page-five words 0..11, skip three-byte headers, FD plus three bytes and FC plus one. FE ends each exactly before the next pointer. File $17BC2 is an extra FE, now generic Static Data 626. Words 12..15 point there but a header crosses into fill. Page-six frames 0..$90 fit count and arrangement plus paired bytes, while the final seven pointers name the layout directory. Terrain evidence now identifies the 67 and 33 layouts, six definition groups and the uncertain 44-byte group suffix. Stamp records use a group ID in byte three. Preserve these distinctions in commentary. Sort by physical offset for review because IDs 625 and 626 follow 624 in stored order.

Reused all 37 visited [scenario entries](scenarios.json), including fourth-demo menu and checkpoint F without patches, artificial defense retirement, ending, bonus and delayed credits. The artificial shortcuts do not prove an unaided clear. No new gameplay or discovery needed after the connected structural checks. No unresolved classification leads. The combined recorded sample spans 4,767 opcode starts and 10,153 bytes, including 3,141 starts and 6,510 bytes without edits. Mapped Observed remains the pass-001 subset, including artificial fetches.

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

| Physical 8 KiB bank | Code | Non-code | Classified | Unknown | Mapped Observed |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| 0 | 0 | 8192 | 8192 | 0 | 0 |
| 1 | 0 | 8192 | 8192 | 0 | 0 |
| 2 | 0 | 8192 | 8192 | 0 | 0 |
| 3 | 0 | 8192 | 8192 | 0 | 0 |
| 4 | 0 | 8192 | 8192 | 0 | 0 |
| 5 | 0 | 8192 | 8192 | 0 | 0 |
| 6 | 0 | 8192 | 8192 | 0 | 0 |
| 7 | 0 | 8192 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 8192 | 0 | 0 |
| 9 | 0 | 8192 | 8192 | 0 | 0 |
| 10 | 4501 | 3691 | 8192 | 0 | 1482 |
| 11 | 4275 | 3917 | 8192 | 0 | 1496 |
| 12 | 533 | 7659 | 8192 | 0 | 514 |
| 13 | 0 | 8192 | 8192 | 0 | 0 |
| 14 | 6577 | 1615 | 8192 | 0 | 3041 |
| 15 | 4574 | 3618 | 8192 | 0 | 3304 |
| All | 20460 | 110628 | 131088 | 0 | 9837 |

626 contiguous regions by offset, all with evidence, 72 labels. Non-code includes 47,703 Data, 40,960 Image, 1,042 Text and 20,923 Padding bytes. Internal validation passed. State, current export and [pass-002 map](../maps/pass-002.json) SHA256 d8d4639c307f3191df5c1d765ad1f6abbe99d3d1682c5870117dd04c03068164. [Verification](pass-002-verification.json) confirms [assembly](../generated/pass-002/game.asm) rebuilt byte identically to da3e007e38d9895dcb76f87a760d4834536e91b8bdb4dafeb8d7cd5bfe14856c. Structural classification complete. Full updated commentary and editorial review pending. [Toolkit report](toolkit-issues.md) retains one confirmed bug NES-1, no suspected bugs, missing features or blockers.

## Redirect 002

[Current audit](redirect/r2-sprites/results.md) verifies individual arrangement capacities, direction edge behavior and opening difficulty lookup. No new structural proposals or unresolved classification ranges.
