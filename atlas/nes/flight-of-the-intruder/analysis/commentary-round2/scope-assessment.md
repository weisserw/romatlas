# Round2 current-source readability and dependency assessment

Input remains pass-002-reviewed:130,603/131,088 classified bytes (99.63%),485 Unknown. Commentary did not change classification, maps, ROM bytes or toolkit. This assessment covers the complete current source inventory; it preserves the52,441 classified bytes of prior review and the immutable round1 snapshot. Final editorial audit remains pending for final acceptance.

## Scope and naming

The6,282-entry physical scaffold still partitions the131,088-byte image without holes/overlap. Every entry and existing meaningful unit has reviewed status, a summary and a current source location. Scope is32,865 Code,94,448 Data,3,290 Text and485 Unknown bytes. All11,100 newly classified Code bytes and67,062 new Data/Text bytes have been reviewed; no classified readability frontier remains. Batches001–008 retain their sound routine/format interpretations. Batch009 finishes bank8 with88 connected family descriptions; its exact groups are in groups009.json. The source now has2,231 semantic code labels and410 named constants/fields. These counts are inventory observations, not quality proofs.

Naming review included all banks: flight/scene and two-axis controls in banks0/1; generic data/resource banks2–5 and10–13 with consumer/format or honest generic boundary notes; positioned screen/coordinate and campaign/text families in banks6/7; raster, control, scope/object and mode families in banks8/9; fixed reset/NMI/mapper, PPU, decimal, composite sprite, motion and audio routines in banks14/15. Existing sound explanations and hardware/object aliases were reused. Scratch addresses whose roles vary and literal selectors whose game meanings remain unknown stay numeric or mechanically named. Generic non-code blocks retain boundary/ambiguity notes rather than invented asset identities. Unknown boundaries remain explicit and unchanged.

All current direct branch/call/jump operands were inspected by physical instruction identity. The scope check resolved319 numeric control operands to existing semantic targets or30 new family continuation labels. Fixed-bank targets use physical banks14/15; switchable callers use their own16KiB pair. Three mapper3 wrapper operands were resolved separately from their explicit post-switch selected view. The one retained numeric control operand is physical116258, fixed CPUC612 calling CPU81F9: the source explicitly qualifies the bank8 contract and does not assign that implementation to every possible caller bank. See control-symbol-assessment.json for exact identities. Labels do not assert reachability or classify a new byte.

## Changed dependencies and concrete corrections

The historical194-candidate prose index was a search aid, not a defect list. It was reconciled with current source gap/unknown/return/bank claims and the exact22 remaining Unknown intervals. Most candidates were useful mechanical uncertainty or already repaired by earlier batches. Existing valid review was retained. Current obsolete gap claims were repaired in banks0/6/7/8/14/15 where their continuations are now classified, including indexed transfer stack balance, allocation failure, effect/randomization tails, contact/type changes, campaign initialization/input/glyph clear, transfer worker and audio order controls. The scene signed-coordinate helper retains its gap limitation near physical0x32DF and0x3476. Briefing ACF2 retains its actual Unknown dispatch/reader tails at0xECFB/0xED01. Bank8 timing/frame gaps and unclassified alternative handlers remain honest boundaries.

Concrete inconsistencies corrected beyond the new inventory:

- E411 is Audio_RequestEffectZero, not an object allocator. Older primary/secondary action and scene descriptions now call it an effect request. Free-slot acquisition remains the separate bank-local scan.
- Flight_FindFreeObject success returns A0/N clear. Exhaustion leaves YFF and N set from DEY, while A retains the last live status. Failure must be tested with N, not A sign.
- Bank8 raster8007 waits for sprite-zero hit set. Its C100 lookup branch targets the immediately following DEY; table values change branch timing, not the loop endpoint. Source preserves timing and now explains the literal loop.
- Inactive-object spawning requires nonnegative displacement below58. Negative displacement returns. Target slew clamp endpoints are64/A0, as encoded, not63/9F. The invalid-target continuation still reaches slew with current Y, so the comment retains the index precondition rather than claiming validation.
- Composite helper9D4C returns minimum/maximum nonzero tile indices, not a count. PreviousPatternCount was renamed PreviousMinimumTile consistently in bank8/9; the transfer request later computes max-minus-min-plus-one. Composite dimensions must support the signed loop tests; all-zero cells keep the sentinelFF/zero result. No unsupported table extent was invented.
- The so-called paired placement transfer only clears the first destination: six rows of six zero tiles,54 queue bytes. Its second destination/dimension fields are loaded but unused in that body. The source now names it ClearPlacementRectangle.

Earlier concrete AD35 asynchronous-yield, EC12/EC13 alternate entry, B9B6 operand and CCEA/D97F qualified return fixes remain intact. Rebuilding does not establish stronger caller or stack contracts.

## Selected-bank wrapper views

Fixed wrappers were checked against actual mapper selection and selected physical consumers, not a CPU alias under their entry view:

| Fixed entry | Selected consumer | Supported continuation |
| --- | --- | --- |
| D972 | bank6 CPU99B0, physical55744 | Direct positioned upload returns with valid position indices and safe PPU access; wrapper restores mapper0. |
| D97F | bank6 CPU983B, physical55371 | Zero-high-table arm returns directly. Nonzero dispatch entries retain their own handler requirements, including the actual unknown98B7 prefix. No blanket normal-return claim. |
| D98C | bank6 CPU9CF8, physical56584 | Signed bounded-pair arms return carry set/clear as documented; wrapper continues in fixed code and restores mapper0. |
| DA10 | bank6 CPU9D43, physical56659 | Coordinate normalization/cell selection returns; fixed wrapper restores mapper0. |
| DA1D | bank6 CPU9C9A, physical56490 | Coordinate slew tail-calls fixed DA10; its bank restoration and return land back in fixed code, then outer wrapper restores mapper0 again. |
| D999/D9C7/D9FC/DA2A | bank6 data/preset/packed-stream consumers | Banked reads use effective[6,7,14,15], preserve caller source/index bounds and restore mapper0; DA2A also restores its NMI gate. |

Mapper values are16KiB selectors, not physical8KiB bank identities. Mapper3 means effective[6,7,14,15]; mapper0 restores[0,1,14,15]. Fixed graphics/stream helpers selecting mapper5 read under[10,11,14,15] then restore the saved mode selector. Their source bounds/PPU/queue preconditions stay explicit. No full gameplay or hardware compatibility claim follows.

## Remaining meaning limits

Exact game identities for control configurations, resources/actions, contact types, visual selectors and audio instruments remain partly uncertain. The code now states established arithmetic, state changes, queue/record formats, loops, bank and stack constraints near the corresponding routines. Larger unknown blocks and genuinely unclassified dispatch/async tails remain raw with explanatory boundaries; this phase neither decoded nor reclassified them. These semantic and structural uncertainties are not skipped classified readability work.

Final gate requires the fresh verification and reading refresh recorded in checkpoint010.json. No final audit, disassembly, redirect, archive, deletion or publication was performed.
